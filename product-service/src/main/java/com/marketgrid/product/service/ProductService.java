package com.marketgrid.product.service;

import com.marketgrid.product.dto.*;
import com.marketgrid.product.model.Product;
import com.marketgrid.product.model.ProductStatus;
import com.marketgrid.product.repository.ProductRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.ArrayList;
import java.util.List;
import java.util.stream.Collectors;

@Service
public class ProductService {

    @Autowired
    private ProductRepository productRepository;

    public ProductResponse createProduct(CreateProductRequest request, String tenantId) {
        if (tenantId == null || tenantId.isBlank()) {
            throw new IllegalArgumentException("Tenant ID is required to create a product");
        }

        Product product = new Product(
                request.getName(),
                request.getDescription(),
                request.getPrice(),
                request.getStockQuantity(),
                request.getCategory(),
                tenantId,
                request.getSku()
        );

        Product saved = productRepository.save(product);
        return mapToResponse(saved);
    }

    public List<ProductResponse> getAllActiveProducts() {
        return productRepository.findByStatus(ProductStatus.ACTIVE)
                .stream()
                .map(this::mapToResponse)
                .collect(Collectors.toList());
    }

    public List<ProductResponse> getProductsByVendor(String tenantId) {
        if (tenantId == null || tenantId.isBlank()) {
            throw new IllegalArgumentException("Tenant ID is required to view vendor inventory");
        }
        return productRepository.findByTenantId(tenantId)
                .stream()
                .map(this::mapToResponse)
                .collect(Collectors.toList());
    }

    public ProductResponse getProductById(Long id) {
        Product product = productRepository.findById(id)
                .orElseThrow(() -> new IllegalArgumentException("Product not found with id: " + id));
        return mapToResponse(product);
    }

    public List<ProductResponse> searchProducts(String category, String query) {
        if (category != null && !category.isBlank()) {
            return productRepository.findByCategoryIgnoreCaseAndStatus(category, ProductStatus.ACTIVE)
                    .stream()
                    .map(this::mapToResponse)
                    .collect(Collectors.toList());
        }
        if (query != null && !query.isBlank()) {
            return productRepository.findByNameContainingIgnoreCaseAndStatus(query, ProductStatus.ACTIVE)
                    .stream()
                    .map(this::mapToResponse)
                    .collect(Collectors.toList());
        }
        return getAllActiveProducts();
    }

    public ProductResponse updateProduct(Long id, CreateProductRequest request, String tenantId) {
        Product product = productRepository.findById(id)
                .orElseThrow(() -> new IllegalArgumentException("Product not found with id: " + id));

        if (tenantId != null && !tenantId.isBlank() && !tenantId.equalsIgnoreCase("PLATFORM_ADMIN")) {
            if (product.getTenantId() != null && !product.getTenantId().equalsIgnoreCase(tenantId.trim())) {
                throw new IllegalArgumentException("Unauthorized: Cannot modify product belonging to tenant: " + product.getTenantId());
            }
        }

        if (request.getName() != null && !request.getName().isBlank()) product.setName(request.getName());
        if (request.getDescription() != null) product.setDescription(request.getDescription());
        if (request.getPrice() != null) product.setPrice(request.getPrice());
        if (request.getStockQuantity() != null) product.setStockQuantity(request.getStockQuantity());
        if (request.getCategory() != null) product.setCategory(request.getCategory());
        if (request.getSku() != null) product.setSku(request.getSku());

        Product saved = productRepository.save(product);
        return mapToResponse(saved);
    }

    public void deleteProduct(Long id, String tenantId) {
        Product product = productRepository.findById(id)
                .orElseThrow(() -> new IllegalArgumentException("Product not found with id: " + id));

        if (tenantId != null && !tenantId.isBlank() && !tenantId.equalsIgnoreCase("PLATFORM_ADMIN")) {
            if (product.getTenantId() != null && !product.getTenantId().equalsIgnoreCase(tenantId.trim())) {
                throw new IllegalArgumentException("Unauthorized: Cannot delete product belonging to tenant: " + product.getTenantId());
            }
        }

        productRepository.delete(product);
    }

    @Transactional
    public ReservationResponse reserveAndDeductStock(ReserveStockRequest request) {
        List<ReservedProductDetail> reservedDetails = new ArrayList<>();

        for (OrderItemReservation item : request.getItems()) {
            Product product = productRepository.findById(item.getProductId())
                    .orElseThrow(() -> new IllegalArgumentException("Product not found with id: " + item.getProductId()));

            if (product.getStatus() != ProductStatus.ACTIVE) {
                throw new IllegalStateException("Product '" + product.getName() + "' is currently out of stock or inactive.");
            }

            if (product.getStockQuantity() < item.getQuantity()) {
                throw new IllegalStateException("Insufficient stock for product '" + product.getName() + "'. Available: "
                        + product.getStockQuantity() + ", Requested: " + item.getQuantity());
            }

            // Deduct stock atomically
            product.setStockQuantity(product.getStockQuantity() - item.getQuantity());
            productRepository.save(product);

            reservedDetails.add(new ReservedProductDetail(
                    product.getId(),
                    product.getName(),
                    product.getPrice(),
                    item.getQuantity(),
                    product.getTenantId()
            ));
        }

        return new ReservationResponse(true, "Inventory successfully reserved and deducted", reservedDetails);
    }

    private ProductResponse mapToResponse(Product p) {
        return new ProductResponse(
                p.getId(),
                p.getName(),
                p.getDescription(),
                p.getPrice(),
                p.getStockQuantity(),
                p.getCategory(),
                p.getTenantId(),
                p.getSku(),
                p.getStatus(),
                p.getCreatedAt()
        );
    }
}

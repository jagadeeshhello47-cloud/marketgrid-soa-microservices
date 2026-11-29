package com.marketgrid.product.service;

import com.marketgrid.product.dto.CreateProductRequest;
import com.marketgrid.product.dto.ProductResponse;
import com.marketgrid.product.model.Product;
import com.marketgrid.product.model.ProductStatus;
import com.marketgrid.product.repository.ProductRepository;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;

import java.math.BigDecimal;
import java.util.Optional;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.*;

@ExtendWith(MockitoExtension.class)
@DisplayName("Unit Tests - ProductService Business Logic & Multi-Tenancy")
public class ProductServiceUnitTest {

    @Mock
    private ProductRepository productRepository;

    @InjectMocks
    private ProductService productService;

    @Test
    @DisplayName("Unit: Create product successfully assigns tenant ID and returns active ProductResponse")
    void testCreateProductSuccess() {
        CreateProductRequest req = new CreateProductRequest();
        req.setName("MacBook Pro M3 Max");
        req.setDescription("Apple flagship workstation laptop");
        req.setPrice(new BigDecimal("249999.00"));
        req.setStockQuantity(15);
        req.setCategory("Electronics");
        req.setSku("MAC-M3-001");

        Product savedProduct = new Product(
                "MacBook Pro M3 Max",
                "Apple flagship workstation laptop",
                new BigDecimal("249999.00"),
                15,
                "Electronics",
                "TENANT_APPLE",
                "MAC-M3-001"
        );
        savedProduct.setId(201L);
        savedProduct.setStatus(ProductStatus.ACTIVE);

        when(productRepository.save(any(Product.class))).thenReturn(savedProduct);

        ProductResponse response = productService.createProduct(req, "TENANT_APPLE");

        assertNotNull(response);
        assertEquals(201L, response.getId());
        assertEquals("MacBook Pro M3 Max", response.getName());
        assertEquals("TENANT_APPLE", response.getTenantId());
        assertEquals(ProductStatus.ACTIVE, response.getStatus());
        verify(productRepository, times(1)).save(any(Product.class));
    }

    @Test
    @DisplayName("Unit: Create product without tenant ID throws IllegalArgumentException")
    void testCreateProductMissingTenantThrowsException() {
        CreateProductRequest req = new CreateProductRequest();
        req.setName("Sony WH-1000XM5");
        req.setPrice(new BigDecimal("29990.00"));

        IllegalArgumentException ex = assertThrows(IllegalArgumentException.class,
                () -> productService.createProduct(req, null));
        assertTrue(ex.getMessage().contains("Tenant ID is required"));
        verify(productRepository, never()).save(any());
    }

    @Test
    @DisplayName("Unit: Update product belonging to another tenant throws Unauthorized error")
    void testUpdateProductUnauthorizedTenantThrowsException() {
        Product existing = new Product("iPhone 16 Pro", "Flagship phone",
                new BigDecimal("119900.00"), 50, "Mobiles", "TENANT_APPLE", "IPH-16");
        existing.setId(301L);

        when(productRepository.findById(301L)).thenReturn(Optional.of(existing));

        CreateProductRequest updateReq = new CreateProductRequest();
        updateReq.setName("Hacked iPhone");

        IllegalArgumentException ex = assertThrows(IllegalArgumentException.class,
                () -> productService.updateProduct(301L, updateReq, "TENANT_SAMSUNG"));

        assertTrue(ex.getMessage().contains("Unauthorized: Cannot modify product belonging to tenant"));
        verify(productRepository, never()).save(existing);
    }

    @Test
    @DisplayName("Unit: Delete product by authorized tenant removes item")
    void testDeleteProductSuccess() {
        Product existing = new Product("OnePlus 12", "Flagship",
                new BigDecimal("64999.00"), 30, "Mobiles", "TENANT_ONEPLUS", "OP-12");
        existing.setId(401L);

        when(productRepository.findById(401L)).thenReturn(Optional.of(existing));

        productService.deleteProduct(401L, "TENANT_ONEPLUS");

        verify(productRepository, times(1)).delete(existing);
    }
}

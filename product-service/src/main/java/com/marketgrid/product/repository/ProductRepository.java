package com.marketgrid.product.repository;

import com.marketgrid.product.model.Product;
import com.marketgrid.product.model.ProductStatus;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public interface ProductRepository extends JpaRepository<Product, Long> {
    List<Product> findByTenantId(String tenantId);
    List<Product> findByStatus(ProductStatus status);
    List<Product> findByCategoryIgnoreCaseAndStatus(String category, ProductStatus status);
    List<Product> findByNameContainingIgnoreCaseAndStatus(String name, ProductStatus status);
    List<Product> findByIdIn(List<Long> ids);
}

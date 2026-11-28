package com.marketgrid.product.controller;

import com.marketgrid.product.dto.CreateProductRequest;
import com.marketgrid.product.dto.ProductResponse;
import com.marketgrid.product.dto.ReserveStockRequest;
import com.marketgrid.product.dto.ReservationResponse;
import com.marketgrid.product.service.ProductService;
import jakarta.validation.Valid;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api/products")
public class ProductController {

    @Autowired
    private ProductService productService;

    @PostMapping
    public ResponseEntity<?> createProduct(
            @Valid @RequestBody CreateProductRequest request,
            @RequestHeader(value = "X-Tenant-Id", required = false) String tenantId,
            @RequestHeader(value = "X-User-Role", required = false) String role) {

        if (tenantId == null || tenantId.isBlank()) {
            return ResponseEntity.status(HttpStatus.FORBIDDEN)
                    .body(Map.of("error", "Tenant ID missing. Only authorized vendors can list products."));
        }

        try {
            ProductResponse response = productService.createProduct(request, tenantId);
            return ResponseEntity.status(HttpStatus.CREATED).body(response);
        } catch (IllegalArgumentException e) {
            return ResponseEntity.badRequest().body(Map.of("error", e.getMessage()));
        }
    }

    @GetMapping
    public ResponseEntity<List<ProductResponse>> getAllProducts(
            @RequestParam(required = false) String category,
            @RequestParam(required = false) String query) {
        if (category != null || query != null) {
            return ResponseEntity.ok(productService.searchProducts(category, query));
        }
        return ResponseEntity.ok(productService.getAllActiveProducts());
    }

    @GetMapping("/vendor")
    public ResponseEntity<?> getVendorProducts(
            @RequestHeader(value = "X-Tenant-Id", required = false) String tenantId) {

        if (tenantId == null || tenantId.isBlank()) {
            return ResponseEntity.status(HttpStatus.FORBIDDEN)
                    .body(Map.of("error", "Tenant ID missing. Must be authenticated as a Vendor."));
        }

        return ResponseEntity.ok(productService.getProductsByVendor(tenantId));
    }

    @GetMapping("/{id}")
    public ResponseEntity<?> getProductById(@PathVariable Long id) {
        try {
            return ResponseEntity.ok(productService.getProductById(id));
        } catch (IllegalArgumentException e) {
            return ResponseEntity.notFound().build();
        }
    }

    @PostMapping("/reserve")
    public ResponseEntity<?> reserveStock(@Valid @RequestBody ReserveStockRequest request) {
        try {
            ReservationResponse response = productService.reserveAndDeductStock(request);
            return ResponseEntity.ok(response);
        } catch (IllegalStateException | IllegalArgumentException e) {
            return ResponseEntity.status(HttpStatus.CONFLICT).body(Map.of("error", e.getMessage()));
        } catch (Exception e) {
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR)
                    .body(Map.of("error", "Reservation failed: " + e.getMessage()));
        }
    }
}

package com.marketgrid.product.controller;

import com.marketgrid.product.dto.CreateProductRequest;
import com.marketgrid.product.dto.ProductResponse;
import com.marketgrid.product.dto.ReserveStockRequest;
import com.marketgrid.product.dto.ReservationResponse;
import com.marketgrid.product.service.ProductService;
import jakarta.validation.Valid;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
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

    @Value("${server.port:8083}")
    private String serverPort;

    @PostMapping
    public ResponseEntity<?> createProduct(
            @Valid @RequestBody CreateProductRequest request,
            @RequestHeader(value = "X-Tenant-Id", required = false) String tenantId,
            @RequestHeader(value = "X-User-Role", required = false) String role) {

        if (tenantId == null || tenantId.isBlank()) {
            return ResponseEntity.status(HttpStatus.FORBIDDEN)
                    .header("X-Service-Instance-Port", serverPort)
                    .body(Map.of("error", "Tenant ID missing. Only authorized vendors can list products."));
        }

        try {
            ProductResponse response = productService.createProduct(request, tenantId);
            return ResponseEntity.status(HttpStatus.CREATED)
                    .header("X-Service-Instance-Port", serverPort)
                    .body(response);
        } catch (IllegalArgumentException e) {
            return ResponseEntity.badRequest().body(Map.of("error", e.getMessage()));
        }
    }

    @GetMapping
    public ResponseEntity<List<ProductResponse>> getAllProducts(
            @RequestParam(required = false) String category,
            @RequestParam(required = false) String query) {
        List<ProductResponse> products;
        if (category != null || query != null) {
            products = productService.searchProducts(category, query);
        } else {
            products = productService.getAllActiveProducts();
        }
        return ResponseEntity.ok()
                .header("X-Service-Instance-Port", serverPort)
                .body(products);
    }

    @GetMapping("/vendor")
    public ResponseEntity<?> getVendorProducts(
            @RequestHeader(value = "X-Tenant-Id", required = false) String tenantId) {

        if (tenantId == null || tenantId.isBlank()) {
            return ResponseEntity.status(HttpStatus.FORBIDDEN)
                    .body(Map.of("error", "Tenant ID missing. Must be authenticated as a Vendor."));
        }

        return ResponseEntity.ok()
                .header("X-Service-Instance-Port", serverPort)
                .body(productService.getProductsByVendor(tenantId));
    }

    @GetMapping("/{id}")
    public ResponseEntity<?> getProductById(@PathVariable Long id) {
        try {
            return ResponseEntity.ok()
                    .header("X-Service-Instance-Port", serverPort)
                    .body(productService.getProductById(id));
        } catch (IllegalArgumentException e) {
            return ResponseEntity.notFound().build();
        }
    }

    @PutMapping("/{id}")
    public ResponseEntity<?> updateProduct(
            @PathVariable Long id,
            @RequestBody CreateProductRequest request,
            @RequestHeader(value = "X-Tenant-Id", required = false) String tenantId,
            @RequestHeader(value = "X-User-Role", required = false) String role) {
        try {
            ProductResponse response = productService.updateProduct(id, request, tenantId);
            return ResponseEntity.ok()
                    .header("X-Service-Instance-Port", serverPort)
                    .body(response);
        } catch (IllegalArgumentException e) {
            return ResponseEntity.status(HttpStatus.BAD_REQUEST)
                    .header("X-Service-Instance-Port", serverPort)
                    .body(Map.of("error", e.getMessage()));
        }
    }

    @DeleteMapping("/{id}")
    public ResponseEntity<?> deleteProduct(
            @PathVariable Long id,
            @RequestHeader(value = "X-Tenant-Id", required = false) String tenantId,
            @RequestHeader(value = "X-User-Role", required = false) String role) {
        try {
            productService.deleteProduct(id, tenantId);
            return ResponseEntity.ok()
                    .header("X-Service-Instance-Port", serverPort)
                    .body(Map.of(
                            "status", "SUCCESS",
                            "message", "Product with ID " + id + " deleted successfully",
                            "deletedId", id,
                            "servedByPort", serverPort
                    ));
        } catch (IllegalArgumentException e) {
            return ResponseEntity.status(HttpStatus.NOT_FOUND)
                    .header("X-Service-Instance-Port", serverPort)
                    .body(Map.of("error", e.getMessage()));
        }
    }

    @PostMapping("/reserve")
    public ResponseEntity<?> reserveStock(@Valid @RequestBody ReserveStockRequest request) {
        try {
            ReservationResponse response = productService.reserveAndDeductStock(request);
            return ResponseEntity.ok()
                    .header("X-Service-Instance-Port", serverPort)
                    .body(response);
        } catch (IllegalStateException | IllegalArgumentException e) {
            return ResponseEntity.status(HttpStatus.CONFLICT).body(Map.of("error", e.getMessage()));
        } catch (Exception e) {
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR)
                    .body(Map.of("error", "Reservation failed: " + e.getMessage()));
        }
    }
}

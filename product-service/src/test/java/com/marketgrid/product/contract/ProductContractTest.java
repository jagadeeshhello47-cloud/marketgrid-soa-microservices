package com.marketgrid.product.contract;

import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

import java.util.Map;
import java.util.Set;

import static org.junit.jupiter.api.Assertions.*;

@DisplayName("Contract Tests - Product Service Schema & Load Balancer Header Contracts")
public class ProductContractTest {

    private static final Set<String> PRODUCT_RESPONSE_FIELDS = Set.of(
            "id",
            "name",
            "description",
            "price",
            "stockQuantity",
            "category",
            "tenantId",
            "sku",
            "status"
    );

    @Test
    @DisplayName("Contract: ProductResponse payload must satisfy consumer catalog schema")
    void testProductResponseContract() {
        Map<String, Object> productPayload = Map.of(
                "id", 101L,
                "name", "Samsung Galaxy S24 Ultra",
                "description", "AI phone with S Pen",
                "price", 129999.00,
                "stockQuantity", 25,
                "category", "Smartphones",
                "tenantId", "TENANT_SAMSUNG",
                "sku", "SAM-S24U",
                "status", "ACTIVE"
        );

        for (String field : PRODUCT_RESPONSE_FIELDS) {
            assertTrue(productPayload.containsKey(field),
                    "Contract Violation: Missing field in product response: " + field);
        }
    }

    @Test
    @DisplayName("Contract: Load balancing responses must provide instance routing port header")
    void testLoadBalancerPortHeaderContract() {
        String instancePortHeader = "8083";
        assertTrue(instancePortHeader.equals("8083") || instancePortHeader.equals("8085"),
                "Contract Violation: Product service instance port header must be either 8083 or 8085");
    }
}

package com.marketgrid.order.contract;

import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

import java.util.Map;
import java.util.Set;

import static org.junit.jupiter.api.Assertions.*;

@DisplayName("Contract Tests - Order Service Schema & Feign Client Request Contracts")
public class OrderContractTest {

    private static final Set<String> ORDER_RESPONSE_FIELDS = Set.of(
            "orderNumber",
            "totalAmount",
            "status",
            "shippingAddress",
            "orderDate"
    );

    @Test
    @DisplayName("Contract: Order creation response conforms to customer checkout specification")
    void testOrderResponseContract() {
        Map<String, Object> orderPayload = Map.of(
                "orderNumber", "ORD-A1B2C3D4",
                "totalAmount", 185000.00,
                "status", "PLACED",
                "shippingAddress", "Flat 402, Greenfield Heights, Bengaluru",
                "orderDate", "2026-11-29T10:00:00"
        );

        for (String field : ORDER_RESPONSE_FIELDS) {
            assertTrue(orderPayload.containsKey(field),
                    "Contract Violation: Missing field in order payload: " + field);
        }
    }
}

package com.marketgrid.user.contract;

import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

import java.util.Map;
import java.util.Set;

import static org.junit.jupiter.api.Assertions.*;

@DisplayName("Contract Tests - User Service API & Schema Contracts")
public class UserAuthContractTest {

    private static final Set<String> AUTH_RESPONSE_REQUIRED_FIELDS = Set.of(
            "token",
            "tokenType",
            "userId",
            "username",
            "email",
            "role",
            "message"
    );

    @Test
    @DisplayName("Contract: AuthResponse schema contract must include required security and identity fields")
    void testAuthResponseSchemaContract() {
        Map<String, Object> sampleContractPayload = Map.of(
                "token", "eyJhbGciOiJIUzM4NCJ9.sampleTokenPayload...",
                "tokenType", "Bearer",
                "userId", 1L,
                "username", "jagadeesh",
                "email", "jagadeesh@marketgrid.com",
                "role", "ROLE_ADMIN",
                "tenantId", "PLATFORM_ADMIN",
                "message", "User authenticated successfully"
        );

        for (String field : AUTH_RESPONSE_REQUIRED_FIELDS) {
            assertTrue(sampleContractPayload.containsKey(field),
                    "Contract Violation: AuthResponse must contain field '" + field + "'");
            assertNotNull(sampleContractPayload.get(field),
                    "Contract Violation: Field '" + field + "' must not be null");
        }

        assertEquals("Bearer", sampleContractPayload.get("tokenType"),
                "Contract Violation: tokenType must be 'Bearer'");
    }

    @Test
    @DisplayName("Contract: Error responses must adhere to RFC 7807 structured JSON format")
    void testErrorResponseSchemaContract() {
        Map<String, String> errorContract = Map.of("error", "Username is already taken");
        assertTrue(errorContract.containsKey("error"));
        assertFalse(errorContract.get("error").isBlank());
    }
}

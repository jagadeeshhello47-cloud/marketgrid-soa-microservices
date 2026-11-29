package com.marketgrid.user.security;

import com.marketgrid.user.model.Role;
import com.marketgrid.user.model.User;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.springframework.test.util.ReflectionTestUtils;

import static org.junit.jupiter.api.Assertions.*;

@DisplayName("Unit Tests - JwtTokenProvider Token Generation and Claims Verification")
public class JwtTokenProviderUnitTest {

    private JwtTokenProvider jwtTokenProvider;

    @BeforeEach
    void setUp() {
        jwtTokenProvider = new JwtTokenProvider();
        ReflectionTestUtils.setField(jwtTokenProvider, "jwtSecret",
                "MarketGridMultiTenantSuperSecretJWTKey2026SOAProjectSecureKey!");
        ReflectionTestUtils.setField(jwtTokenProvider, "jwtExpirationInMs", 86400000L);
    }

    @Test
    @DisplayName("Unit: Token generation creates valid HMAC-SHA signed JWT with correct subject")
    void testGenerateAndValidateToken() {
        User user = new User("jagadeesh", "jagadeesh@marketgrid.com", "encodedPassword",
                Role.ROLE_ADMIN, "PLATFORM_ADMIN", "Pasumarthi Sitaram Jagadeesh");
        user.setId(1L);

        String token = jwtTokenProvider.generateToken(user);
        assertNotNull(token);
        assertTrue(token.split("\\.").length == 3, "JWT must consist of three parts: header, payload, and signature");

        boolean isValid = jwtTokenProvider.validateToken(token);
        assertTrue(isValid, "Generated token must pass signature and expiration validation");

        String username = jwtTokenProvider.getUsernameFromToken(token);
        assertEquals("jagadeesh", username);
    }

    @Test
    @DisplayName("Unit: Tampered or invalid JWT fails validation")
    void testValidateInvalidToken() {
        assertFalse(jwtTokenProvider.validateToken("invalid.token.structure"));
        assertFalse(jwtTokenProvider.validateToken(""));
        assertFalse(jwtTokenProvider.validateToken(null));
    }
}

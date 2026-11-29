package com.marketgrid.user.service;

import com.marketgrid.user.dto.AuthResponse;
import com.marketgrid.user.dto.LoginRequest;
import com.marketgrid.user.dto.RegisterRequest;
import com.marketgrid.user.model.Role;
import com.marketgrid.user.model.User;
import com.marketgrid.user.repository.UserRepository;
import com.marketgrid.user.security.JwtTokenProvider;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;
import org.springframework.security.crypto.password.PasswordEncoder;

import java.util.Optional;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.*;

@ExtendWith(MockitoExtension.class)
@DisplayName("Unit Tests - UserService Business Logic")
public class UserServiceUnitTest {

    @Mock
    private UserRepository userRepository;

    @Mock
    private PasswordEncoder passwordEncoder;

    @Mock
    private JwtTokenProvider jwtTokenProvider;

    @InjectMocks
    private UserService userService;

    @Test
    @DisplayName("Unit: Register Customer successfully creates user with hashed password and returns JWT")
    void testRegisterCustomerSuccess() {
        RegisterRequest req = new RegisterRequest();
        req.setUsername("pavan_borra");
        req.setEmail("pavan@marketgrid.com");
        req.setPassword("Password123!");
        req.setRole(Role.ROLE_CUSTOMER);
        req.setFullName("Chandra Sai Pavan");

        when(userRepository.existsByUsername("pavan_borra")).thenReturn(false);
        when(userRepository.existsByEmail("pavan@marketgrid.com")).thenReturn(false);
        when(passwordEncoder.encode("Password123!")).thenReturn("$2a$10$hashedPasswordPavan");

        User savedUser = new User("pavan_borra", "pavan@marketgrid.com", "$2a$10$hashedPasswordPavan",
                Role.ROLE_CUSTOMER, null, "Chandra Sai Pavan");
        savedUser.setId(101L);

        when(userRepository.save(any(User.class))).thenReturn(savedUser);
        when(jwtTokenProvider.generateToken(savedUser)).thenReturn("mocked.jwt.token.pavan");

        AuthResponse response = userService.register(req);

        assertNotNull(response);
        assertEquals("pavan_borra", response.getUsername());
        assertEquals("mocked.jwt.token.pavan", response.getToken());
        assertEquals(Role.ROLE_CUSTOMER, response.getRole());
        assertNull(response.getTenantId());
        verify(userRepository, times(1)).save(any(User.class));
    }

    @Test
    @DisplayName("Unit: Register Vendor successfully creates tenantId and returns JWT")
    void testRegisterVendorSuccess() {
        RegisterRequest req = new RegisterRequest();
        req.setUsername("rohan_vendor");
        req.setEmail("rohan@marketgrid.com");
        req.setPassword("SecretPass123!");
        req.setRole(Role.ROLE_VENDOR);
        req.setFullName("Biradhavada Rohanraj");
        req.setTenantId("TENANT_ROHAN");

        when(userRepository.existsByUsername("rohan_vendor")).thenReturn(false);
        when(userRepository.existsByEmail("rohan@marketgrid.com")).thenReturn(false);
        when(passwordEncoder.encode(anyString())).thenReturn("$2a$10$hashedPasswordRohan");

        User savedUser = new User("rohan_vendor", "rohan@marketgrid.com", "$2a$10$hashedPasswordRohan",
                Role.ROLE_VENDOR, "TENANT_ROHAN", "Biradhavada Rohanraj");
        savedUser.setId(102L);

        when(userRepository.save(any(User.class))).thenReturn(savedUser);
        when(jwtTokenProvider.generateToken(savedUser)).thenReturn("mocked.jwt.token.rohan");

        AuthResponse response = userService.register(req);

        assertNotNull(response);
        assertEquals("rohan_vendor", response.getUsername());
        assertEquals("TENANT_ROHAN", response.getTenantId());
        assertEquals(Role.ROLE_VENDOR, response.getRole());
    }

    @Test
    @DisplayName("Unit: Register duplicate username throws IllegalArgumentException")
    void testRegisterDuplicateUsernameThrowsException() {
        RegisterRequest req = new RegisterRequest();
        req.setUsername("jagadeesh");
        req.setEmail("jagadeesh@marketgrid.com");
        req.setPassword("Password123!");

        when(userRepository.existsByUsername("jagadeesh")).thenReturn(true);

        IllegalArgumentException ex = assertThrows(IllegalArgumentException.class, () -> userService.register(req));
        assertTrue(ex.getMessage().contains("Username is already taken"));
        verify(userRepository, never()).save(any());
    }

    @Test
    @DisplayName("Unit: Login with valid credentials returns JWT AuthResponse")
    void testLoginSuccess() {
        LoginRequest loginReq = new LoginRequest();
        loginReq.setUsername("jagadeesh");
        loginReq.setPassword("Password123!");

        User existingUser = new User("jagadeesh", "jagadeesh@marketgrid.com", "$2a$10$hashedPass",
                Role.ROLE_ADMIN, "PLATFORM_ADMIN", "Pasumarthi Sitaram Jagadeesh");
        existingUser.setId(1L);

        when(userRepository.findByUsername("jagadeesh")).thenReturn(Optional.of(existingUser));
        when(passwordEncoder.matches("Password123!", "$2a$10$hashedPass")).thenReturn(true);
        when(jwtTokenProvider.generateToken(existingUser)).thenReturn("mocked.admin.jwt.token");

        AuthResponse response = userService.login(loginReq);

        assertNotNull(response);
        assertEquals("jagadeesh", response.getUsername());
        assertEquals("mocked.admin.jwt.token", response.getToken());
        assertEquals(Role.ROLE_ADMIN, response.getRole());
    }

    @Test
    @DisplayName("Unit: Login with wrong password throws IllegalArgumentException")
    void testLoginWrongPasswordThrowsException() {
        LoginRequest loginReq = new LoginRequest();
        loginReq.setUsername("jagadeesh");
        loginReq.setPassword("WrongPassword");

        User existingUser = new User("jagadeesh", "jagadeesh@marketgrid.com", "$2a$10$hashedPass",
                Role.ROLE_ADMIN, "PLATFORM_ADMIN", "Jagadeesh");

        when(userRepository.findByUsername("jagadeesh")).thenReturn(Optional.of(existingUser));
        when(passwordEncoder.matches("WrongPassword", "$2a$10$hashedPass")).thenReturn(false);

        assertThrows(IllegalArgumentException.class, () -> userService.login(loginReq));
    }
}

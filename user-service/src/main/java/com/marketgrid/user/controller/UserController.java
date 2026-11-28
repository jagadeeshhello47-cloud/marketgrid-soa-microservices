package com.marketgrid.user.controller;

import com.marketgrid.user.dto.UserProfileResponse;
import com.marketgrid.user.service.UserService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.Map;

@RestController
@RequestMapping("/api/users")
public class UserController {

    @Autowired
    private UserService userService;

    @GetMapping("/profile")
    public ResponseEntity<?> getProfile(
            @RequestHeader(value = "X-User-Name", required = false) String headerUsername,
            @RequestParam(value = "username", required = false) String paramUsername) {
        String targetUsername = (headerUsername != null && !headerUsername.isBlank()) ? headerUsername : paramUsername;

        if (targetUsername == null || targetUsername.isBlank()) {
            return ResponseEntity.badRequest().body(Map.of("error", "Username not provided in headers or parameters"));
        }

        try {
            UserProfileResponse profile = userService.getProfile(targetUsername);
            return ResponseEntity.ok(profile);
        } catch (IllegalArgumentException e) {
            return ResponseEntity.notFound().build();
        }
    }

    @GetMapping("/{id}")
    public ResponseEntity<?> getById(@PathVariable Long id) {
        try {
            UserProfileResponse profile = userService.getProfileById(id);
            return ResponseEntity.ok(profile);
        } catch (IllegalArgumentException e) {
            return ResponseEntity.notFound().build();
        }
    }
}

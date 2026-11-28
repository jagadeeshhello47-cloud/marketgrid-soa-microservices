package com.marketgrid.gateway.filter;

import org.springframework.http.HttpMethod;
import org.springframework.http.server.reactive.ServerHttpRequest;
import org.springframework.stereotype.Component;

import java.util.List;
import java.util.function.Predicate;

@Component
public class RouteValidator {

    public static final List<String> OPEN_API_ENDPOINTS = List.of(
            "/api/auth/register",
            "/api/auth/login",
            "/api/auth/delete",
            "/eureka",
            "/actuator"
    );

    public Predicate<ServerHttpRequest> isSecured = request -> {
        String path = request.getURI().getPath();
        HttpMethod method = request.getMethod();

        // Allow CORS preflight requests
        if (HttpMethod.OPTIONS.equals(method)) {
            return false;
        }

        // Public browsing of products and vendor directory without authentication
        if (HttpMethod.GET.equals(method) && (
                path.equals("/api/products") ||
                path.startsWith("/api/products/search") ||
                path.matches("/api/products/\\d+") ||
                path.equals("/api/vendors")
        )) {
            return false;
        }

        // Public check for open endpoints
        return OPEN_API_ENDPOINTS.stream().noneMatch(uri -> path.startsWith(uri));
    };
}

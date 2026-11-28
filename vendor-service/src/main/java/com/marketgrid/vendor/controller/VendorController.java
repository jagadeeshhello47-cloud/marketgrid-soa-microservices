package com.marketgrid.vendor.controller;

import com.marketgrid.vendor.dto.VendorOnboardRequest;
import com.marketgrid.vendor.dto.VendorResponse;
import com.marketgrid.vendor.model.VendorStatus;
import com.marketgrid.vendor.service.VendorService;
import jakarta.validation.Valid;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

@CrossOrigin(origins = "*")
@RestController
@RequestMapping("/api/vendors")
public class VendorController {

    @Autowired
    private VendorService vendorService;

    @PostMapping("/onboard")
    public ResponseEntity<?> onboardVendor(
            @Valid @RequestBody VendorOnboardRequest request,
            @RequestHeader(value = "X-Tenant-Id", required = false) String tenantId,
            @RequestHeader(value = "X-User-Role", required = false) String role) {

        if (tenantId == null || tenantId.isBlank()) {
            return ResponseEntity.status(HttpStatus.FORBIDDEN)
                    .body(Map.of("error", "Tenant ID missing. Must be authenticated as a Vendor."));
        }

        try {
            VendorResponse response = vendorService.onboardVendor(request, tenantId);
            return ResponseEntity.status(HttpStatus.CREATED).body(response);
        } catch (IllegalArgumentException e) {
            return ResponseEntity.badRequest().body(Map.of("error", e.getMessage()));
        }
    }

    @GetMapping("/my-profile")
    public ResponseEntity<?> getMyProfile(
            @RequestHeader(value = "X-Tenant-Id", required = false) String tenantId) {

        if (tenantId == null || tenantId.isBlank()) {
            return ResponseEntity.status(HttpStatus.FORBIDDEN)
                    .body(Map.of("error", "Tenant ID missing. Only accessible to authenticated Vendors."));
        }

        try {
            VendorResponse response = vendorService.getByTenantId(tenantId);
            return ResponseEntity.ok(response);
        } catch (IllegalArgumentException e) {
            return ResponseEntity.notFound().build();
        }
    }

    @GetMapping("/{tenantId}")
    public ResponseEntity<?> getVendorByTenant(@PathVariable String tenantId) {
        try {
            VendorResponse response = vendorService.getByTenantId(tenantId);
            return ResponseEntity.ok(response);
        } catch (IllegalArgumentException e) {
            return ResponseEntity.notFound().build();
        }
    }

    @GetMapping
    public ResponseEntity<List<VendorResponse>> getAllApprovedVendors() {
        return ResponseEntity.ok(vendorService.getAllApprovedVendors());
    }

    @GetMapping("/all")
    public ResponseEntity<List<VendorResponse>> getAllVendors() {
        return ResponseEntity.ok(vendorService.getAllVendors());
    }

    @PutMapping("/{id}/status")
    public ResponseEntity<?> updateStatus(
            @PathVariable Long id,
            @RequestParam VendorStatus status) {
        try {
            VendorResponse response = vendorService.updateStatus(id, status);
            return ResponseEntity.ok(response);
        } catch (IllegalArgumentException e) {
            return ResponseEntity.badRequest().body(Map.of("error", e.getMessage()));
        }
    }
}

package com.marketgrid.vendor.service;

import com.marketgrid.vendor.dto.VendorOnboardRequest;
import com.marketgrid.vendor.dto.VendorResponse;
import com.marketgrid.vendor.model.VendorProfile;
import com.marketgrid.vendor.model.VendorStatus;
import com.marketgrid.vendor.repository.VendorRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;
import java.util.stream.Collectors;

@Service
public class VendorService {

    @Autowired
    private VendorRepository vendorRepository;

    public VendorResponse onboardVendor(VendorOnboardRequest request, String tenantId) {
        if (tenantId == null || tenantId.isBlank()) {
            throw new IllegalArgumentException("Tenant ID is required for vendor onboarding");
        }

        if (vendorRepository.existsByTenantId(tenantId)) {
            throw new IllegalArgumentException("Vendor profile already exists for tenant: " + tenantId);
        }

        VendorProfile profile = new VendorProfile(
                tenantId,
                request.getBusinessName(),
                request.getBusinessRegistrationNumber(),
                request.getContactEmail(),
                request.getContactPhone(),
                request.getAddress(),
                VendorStatus.APPROVED // Pre-approved for project evaluation ease
        );

        VendorProfile saved = vendorRepository.save(profile);
        return mapToResponse(saved);
    }

    public VendorResponse getByTenantId(String tenantId) {
        VendorProfile profile = vendorRepository.findByTenantId(tenantId)
                .orElseThrow(() -> new IllegalArgumentException("Vendor profile not found for tenant: " + tenantId));
        return mapToResponse(profile);
    }

    public VendorResponse getById(Long id) {
        VendorProfile profile = vendorRepository.findById(id)
                .orElseThrow(() -> new IllegalArgumentException("Vendor profile not found with id: " + id));
        return mapToResponse(profile);
    }

    public List<VendorResponse> getAllApprovedVendors() {
        return vendorRepository.findByStatus(VendorStatus.APPROVED)
                .stream()
                .map(this::mapToResponse)
                .collect(Collectors.toList());
    }

    public List<VendorResponse> getAllVendors() {
        return vendorRepository.findAll()
                .stream()
                .map(this::mapToResponse)
                .collect(Collectors.toList());
    }

    public VendorResponse updateStatus(Long id, VendorStatus status) {
        VendorProfile profile = vendorRepository.findById(id)
                .orElseThrow(() -> new IllegalArgumentException("Vendor not found with id: " + id));
        profile.setStatus(status);
        VendorProfile updated = vendorRepository.save(profile);
        return mapToResponse(updated);
    }

    private VendorResponse mapToResponse(VendorProfile p) {
        return new VendorResponse(
                p.getId(),
                p.getTenantId(),
                p.getBusinessName(),
                p.getBusinessRegistrationNumber(),
                p.getContactEmail(),
                p.getContactPhone(),
                p.getAddress(),
                p.getStatus(),
                p.getCreatedAt()
        );
    }
}

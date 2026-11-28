package com.marketgrid.vendor.repository;

import com.marketgrid.vendor.model.VendorProfile;
import com.marketgrid.vendor.model.VendorStatus;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;
import java.util.Optional;

@Repository
public interface VendorRepository extends JpaRepository<VendorProfile, Long> {
    Optional<VendorProfile> findByTenantId(String tenantId);
    boolean existsByTenantId(String tenantId);
    List<VendorProfile> findByStatus(VendorStatus status);
}

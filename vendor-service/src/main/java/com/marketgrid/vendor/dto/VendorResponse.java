package com.marketgrid.vendor.dto;

import com.marketgrid.vendor.model.VendorStatus;
import java.time.LocalDateTime;

public class VendorResponse {
    private Long id;
    private String tenantId;
    private String businessName;
    private String businessRegistrationNumber;
    private String contactEmail;
    private String contactPhone;
    private String address;
    private VendorStatus status;
    private LocalDateTime createdAt;

    public VendorResponse() {
    }

    public VendorResponse(Long id, String tenantId, String businessName, String businessRegistrationNumber, String contactEmail, String contactPhone, String address, VendorStatus status, LocalDateTime createdAt) {
        this.id = id;
        this.tenantId = tenantId;
        this.businessName = businessName;
        this.businessRegistrationNumber = businessRegistrationNumber;
        this.contactEmail = contactEmail;
        this.contactPhone = contactPhone;
        this.address = address;
        this.status = status;
        this.createdAt = createdAt;
    }

    public Long getId() {
        return id;
    }

    public void setId(Long id) {
        this.id = id;
    }

    public String getTenantId() {
        return tenantId;
    }

    public void setTenantId(String tenantId) {
        this.tenantId = tenantId;
    }

    public String getBusinessName() {
        return businessName;
    }

    public void setBusinessName(String businessName) {
        this.businessName = businessName;
    }

    public String getBusinessRegistrationNumber() {
        return businessRegistrationNumber;
    }

    public void setBusinessRegistrationNumber(String businessRegistrationNumber) {
        this.businessRegistrationNumber = businessRegistrationNumber;
    }

    public String getContactEmail() {
        return contactEmail;
    }

    public void setContactEmail(String contactEmail) {
        this.contactEmail = contactEmail;
    }

    public String getContactPhone() {
        return contactPhone;
    }

    public void setContactPhone(String contactPhone) {
        this.contactPhone = contactPhone;
    }

    public String getAddress() {
        return address;
    }

    public void setAddress(String address) {
        this.address = address;
    }

    public VendorStatus getStatus() {
        return status;
    }

    public void setStatus(VendorStatus status) {
        this.status = status;
    }

    public LocalDateTime getCreatedAt() {
        return createdAt;
    }

    public void setCreatedAt(LocalDateTime createdAt) {
        this.createdAt = createdAt;
    }
}

package com.marketgrid.order.dto.client;

import java.math.BigDecimal;

public class ReservedProductDetail {
    private Long productId;
    private String productName;
    private BigDecimal unitPrice;
    private Integer quantity;
    private String vendorTenantId;

    public ReservedProductDetail() {
    }

    public ReservedProductDetail(Long productId, String productName, BigDecimal unitPrice, Integer quantity, String vendorTenantId) {
        this.productId = productId;
        this.productName = productName;
        this.unitPrice = unitPrice;
        this.quantity = quantity;
        this.vendorTenantId = vendorTenantId;
    }

    public Long getProductId() {
        return productId;
    }

    public void setProductId(Long productId) {
        this.productId = productId;
    }

    public String getProductName() {
        return productName;
    }

    public void setProductName(String productName) {
        this.productName = productName;
    }

    public BigDecimal getUnitPrice() {
        return unitPrice;
    }

    public void setUnitPrice(BigDecimal unitPrice) {
        this.unitPrice = unitPrice;
    }

    public Integer getQuantity() {
        return quantity;
    }

    public void setQuantity(Integer quantity) {
        this.quantity = quantity;
    }

    public String getVendorTenantId() {
        return vendorTenantId;
    }

    public void setVendorTenantId(String vendorTenantId) {
        this.vendorTenantId = vendorTenantId;
    }
}

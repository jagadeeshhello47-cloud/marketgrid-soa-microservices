package com.marketgrid.order.dto.client;

public class OrderItemReservation {
    private Long productId;
    private Integer quantity;

    public OrderItemReservation() {
    }

    public OrderItemReservation(Long productId, Integer quantity) {
        this.productId = productId;
        this.quantity = quantity;
    }

    public Long getProductId() {
        return productId;
    }

    public void setProductId(Long productId) {
        this.productId = productId;
    }

    public Integer getQuantity() {
        return quantity;
    }

    public void setQuantity(Integer quantity) {
        this.quantity = quantity;
    }
}

package com.marketgrid.product.dto;

import jakarta.validation.Valid;
import jakarta.validation.constraints.NotEmpty;
import java.util.List;

public class ReserveStockRequest {

    @NotEmpty(message = "Items list cannot be empty")
    @Valid
    private List<OrderItemReservation> items;

    public ReserveStockRequest() {
    }

    public ReserveStockRequest(List<OrderItemReservation> items) {
        this.items = items;
    }

    public List<OrderItemReservation> getItems() {
        return items;
    }

    public void setItems(List<OrderItemReservation> items) {
        this.items = items;
    }
}

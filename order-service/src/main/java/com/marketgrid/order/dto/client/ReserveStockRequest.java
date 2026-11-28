package com.marketgrid.order.dto.client;

import java.util.List;

public class ReserveStockRequest {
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

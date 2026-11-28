package com.marketgrid.order.dto.client;

import java.util.List;

public class ReservationResponse {
    private boolean success;
    private String message;
    private List<ReservedProductDetail> items;

    public ReservationResponse() {
    }

    public ReservationResponse(boolean success, String message, List<ReservedProductDetail> items) {
        this.success = success;
        this.message = message;
        this.items = items;
    }

    public boolean isSuccess() {
        return success;
    }

    public void setSuccess(boolean success) {
        this.success = success;
    }

    public String getMessage() {
        return message;
    }

    public void setMessage(String message) {
        this.message = message;
    }

    public List<ReservedProductDetail> getItems() {
        return items;
    }

    public void setItems(List<ReservedProductDetail> items) {
        this.items = items;
    }
}

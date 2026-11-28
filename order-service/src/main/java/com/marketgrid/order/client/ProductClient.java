package com.marketgrid.order.client;

import com.marketgrid.order.dto.client.ReservationResponse;
import com.marketgrid.order.dto.client.ReserveStockRequest;
import org.springframework.cloud.openfeign.FeignClient;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;

@FeignClient(name = "product-service")
public interface ProductClient {

    @PostMapping("/api/products/reserve")
    ReservationResponse reserveStock(@RequestBody ReserveStockRequest request);
}

package com.marketgrid.order.service;

import com.marketgrid.order.client.ProductClient;
import com.marketgrid.order.dto.*;
import com.marketgrid.order.dto.client.OrderItemReservation;
import com.marketgrid.order.dto.client.ReservationResponse;
import com.marketgrid.order.dto.client.ReserveStockRequest;
import com.marketgrid.order.dto.client.ReservedProductDetail;
import com.marketgrid.order.model.Order;
import com.marketgrid.order.model.OrderItem;
import com.marketgrid.order.model.OrderStatus;
import com.marketgrid.order.repository.OrderItemRepository;
import com.marketgrid.order.repository.OrderRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.math.BigDecimal;
import java.util.List;
import java.util.UUID;
import java.util.stream.Collectors;

@Service
public class OrderService {

    @Autowired
    private OrderRepository orderRepository;

    @Autowired
    private OrderItemRepository orderItemRepository;

    @Autowired
    private ProductClient productClient;

    @Transactional
    public OrderResponse placeOrder(CreateOrderRequest request, Long customerId, String username) {
        if (customerId == null) {
            throw new IllegalArgumentException("Customer identification missing. Authentication required.");
        }

        // 1. Prepare inter-service stock reservation payload
        List<OrderItemReservation> reservationItems = request.getItems().stream()
                .map(item -> new OrderItemReservation(item.getProductId(), item.getQuantity()))
                .collect(Collectors.toList());

        ReserveStockRequest reserveStockRequest = new ReserveStockRequest(reservationItems);

        // 2. Call Product Service via OpenFeign
        ReservationResponse reservationResponse;
        try {
            reservationResponse = productClient.reserveStock(reserveStockRequest);
        } catch (Exception e) {
            throw new IllegalStateException("Failed to communicate with Product Service: " + e.getMessage());
        }

        if (reservationResponse == null || !reservationResponse.isSuccess() || reservationResponse.getItems() == null) {
            throw new IllegalStateException("Stock reservation failed: "
                    + (reservationResponse != null ? reservationResponse.getMessage() : "Unknown product service error"));
        }

        // 3. Compute total order amount
        BigDecimal totalAmount = BigDecimal.ZERO;
        for (ReservedProductDetail detail : reservationResponse.getItems()) {
            BigDecimal subtotal = detail.getUnitPrice().multiply(BigDecimal.valueOf(detail.getQuantity()));
            totalAmount = totalAmount.add(subtotal);
        }

        // 4. Create Order Entity
        String orderNumber = "ORD-" + UUID.randomUUID().toString().substring(0, 8).toUpperCase();
        Order order = new Order(
                orderNumber,
                customerId,
                username,
                request.getShippingAddress(),
                totalAmount
        );

        // 5. Populate multi-vendor order items
        for (ReservedProductDetail detail : reservationResponse.getItems()) {
            BigDecimal subtotal = detail.getUnitPrice().multiply(BigDecimal.valueOf(detail.getQuantity()));
            OrderItem orderItem = new OrderItem(
                    detail.getProductId(),
                    detail.getProductName(),
                    detail.getQuantity(),
                    detail.getUnitPrice(),
                    subtotal,
                    detail.getVendorTenantId()
            );
            order.addItem(orderItem);
        }

        Order savedOrder = orderRepository.save(order);
        return mapToOrderResponse(savedOrder);
    }

    public List<OrderResponse> getCustomerOrders(Long customerId) {
        return orderRepository.findByCustomerIdOrderByCreatedAtDesc(customerId)
                .stream()
                .map(this::mapToOrderResponse)
                .collect(Collectors.toList());
    }

    public List<VendorOrderItemResponse> getVendorOrders(String vendorTenantId) {
        if (vendorTenantId == null || vendorTenantId.isBlank()) {
            throw new IllegalArgumentException("Tenant ID is required for vendor order retrieval");
        }

        return orderItemRepository.findByVendorTenantIdOrderByIdDesc(vendorTenantId)
                .stream()
                .map(item -> new VendorOrderItemResponse(
                        item.getId(),
                        item.getOrder().getId(),
                        item.getOrder().getOrderNumber(),
                        item.getOrder().getCustomerId(),
                        item.getOrder().getCustomerUsername(),
                        item.getProductId(),
                        item.getProductName(),
                        item.getQuantity(),
                        item.getUnitPrice(),
                        item.getSubtotal(),
                        item.getVendorTenantId(),
                        item.getOrder().getStatus(),
                        item.getOrder().getCreatedAt(),
                        item.getOrder().getShippingAddress()
                ))
                .collect(Collectors.toList());
    }

    public OrderResponse getOrderById(Long id) {
        Order order = orderRepository.findById(id)
                .orElseThrow(() -> new IllegalArgumentException("Order not found with id: " + id));
        return mapToOrderResponse(order);
    }

    private OrderResponse mapToOrderResponse(Order order) {
        List<OrderItemResponse> itemResponses = order.getItems().stream()
                .map(item -> new OrderItemResponse(
                        item.getId(),
                        item.getProductId(),
                        item.getProductName(),
                        item.getQuantity(),
                        item.getUnitPrice(),
                        item.getSubtotal(),
                        item.getVendorTenantId()
                ))
                .collect(Collectors.toList());

        return new OrderResponse(
                order.getId(),
                order.getOrderNumber(),
                order.getCustomerId(),
                order.getCustomerUsername(),
                order.getShippingAddress(),
                order.getTotalAmount(),
                order.getStatus(),
                itemResponses,
                order.getCreatedAt()
        );
    }
}

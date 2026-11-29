package com.marketgrid.order.service;

import com.marketgrid.order.client.ProductClient;
import com.marketgrid.order.dto.CreateOrderItemRequest;
import com.marketgrid.order.dto.CreateOrderRequest;
import com.marketgrid.order.dto.OrderResponse;
import com.marketgrid.order.dto.client.ReservationResponse;
import com.marketgrid.order.dto.client.ReservedProductDetail;
import com.marketgrid.order.model.Order;
import com.marketgrid.order.model.OrderStatus;
import com.marketgrid.order.repository.OrderItemRepository;
import com.marketgrid.order.repository.OrderRepository;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;

import java.math.BigDecimal;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.*;

@ExtendWith(MockitoExtension.class)
@DisplayName("Unit Tests - OrderService Inter-Service Communication & Placement Logic")
public class OrderServiceUnitTest {

    @Mock
    private OrderRepository orderRepository;

    @Mock
    private OrderItemRepository orderItemRepository;

    @Mock
    private ProductClient productClient;

    @InjectMocks
    private OrderService orderService;

    @Test
    @DisplayName("Unit: Place order reserves stock via Feign Client and calculates order total")
    void testPlaceOrderSuccess() {
        CreateOrderRequest request = new CreateOrderRequest();
        CreateOrderItemRequest itemReq = new CreateOrderItemRequest();
        itemReq.setProductId(1L);
        itemReq.setQuantity(2);
        request.setItems(List.of(itemReq));
        request.setShippingAddress("Flat 402, Green Valley, Hyderabad");

        ReservedProductDetail reservedItem = new ReservedProductDetail(
                1L,
                "Dell XPS 15",
                new BigDecimal("185000.00"),
                2,
                "TENANT_DELL",
                new BigDecimal("370000.00")
        );
        ReservationResponse resResponse = new ReservationResponse(
                true,
                "Stock reserved successfully",
                List.of(reservedItem),
                new BigDecimal("370000.00")
        );

        when(productClient.reserveStock(any())).thenReturn(resResponse);

        Order savedOrder = new Order(
                "ORD-TEST123456",
                10L,
                "jagadeesh",
                new BigDecimal("370000.00"),
                "Flat 402, Green Valley, Hyderabad"
        );
        savedOrder.setId(501L);
        savedOrder.setStatus(OrderStatus.PLACED);

        when(orderRepository.save(any(Order.class))).thenReturn(savedOrder);
        when(orderItemRepository.save(any())).thenAnswer(invocation -> invocation.getArgument(0));

        OrderResponse response = orderService.placeOrder(request, 10L, "jagadeesh");

        assertNotNull(response);
        assertEquals("ORD-TEST123456", response.getOrderNumber());
        assertEquals(new BigDecimal("370000.00"), response.getTotalAmount());
        assertEquals(OrderStatus.PLACED, response.getStatus());
        verify(productClient, times(1)).reserveStock(any());
        verify(orderRepository, times(1)).save(any(Order.class));
    }

    @Test
    @DisplayName("Unit: Placing order with empty items throws IllegalArgumentException")
    void testPlaceOrderEmptyItemsThrowsException() {
        CreateOrderRequest request = new CreateOrderRequest();
        request.setItems(List.of());
        request.setShippingAddress("Some address");

        assertThrows(IllegalArgumentException.class, () -> orderService.placeOrder(request, 1L, "user"));
        verify(productClient, never()).reserveStock(any());
    }
}

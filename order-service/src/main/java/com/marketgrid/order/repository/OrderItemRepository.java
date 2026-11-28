package com.marketgrid.order.repository;

import com.marketgrid.order.model.OrderItem;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public interface OrderItemRepository extends JpaRepository<OrderItem, Long> {
    List<OrderItem> findByVendorTenantIdOrderByIdDesc(String vendorTenantId);
}

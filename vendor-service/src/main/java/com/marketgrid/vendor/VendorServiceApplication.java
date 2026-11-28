package com.marketgrid.vendor;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.cloud.client.discovery.EnableDiscoveryClient;

/**
 * Vendor Profile and Tenant Management Service for MarketGrid.
 * Manages vendor accounts, tenant business profiles, and marketplace vendor directory.
 */
@SpringBootApplication
@EnableDiscoveryClient
public class VendorServiceApplication {

    public static void main(String[] args) {
        SpringApplication.run(VendorServiceApplication.class, args);
    }
}

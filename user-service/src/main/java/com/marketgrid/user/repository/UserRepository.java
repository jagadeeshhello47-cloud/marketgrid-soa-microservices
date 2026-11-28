package com.marketgrid.user.repository;

import com.marketgrid.user.model.User;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.Optional;

@Repository
public interface UserRepository extends JpaRepository<User, Long> {
    Optional<User> findByUsername(String username);
    Optional<User> findByEmail(String email);
    Optional<User> findByTenantId(String tenantId);
    boolean existsByUsername(String username);
    boolean existsByEmail(String email);
}

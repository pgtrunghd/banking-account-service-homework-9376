package com.banking;

import java.util.Map;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.boot.CommandLineRunner;
import org.springframework.context.annotation.Bean;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

@SpringBootApplication
@RestController
public class BankingApplication {
    private static final Logger log = LoggerFactory.getLogger(BankingApplication.class);
    private final JdbcTemplate jdbc;
    public BankingApplication(JdbcTemplate jdbc) { this.jdbc = jdbc; }
    public static void main(String[] args) { SpringApplication.run(BankingApplication.class, args); }

    @Bean
    CommandLineRunner checkDatabase() {
        return args -> log.info("Connected to database: {}", jdbc.queryForObject("SELECT current_database()", String.class));
    }

    @GetMapping("/health/database")
    public Map<String, Object> database() {
        return Map.of("database", jdbc.queryForObject("SELECT current_database()", String.class),
                      "result", jdbc.queryForObject("SELECT 1", Integer.class));
    }
}

package com.jsp.ecommerce.controller;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestParam;

import com.jsp.ecommerce.service.GeneralService;
import com.jsp.ecommerce.repository.ProductRepository;
import com.jsp.ecommerce.entity.Product;
import com.jsp.ecommerce.dto.Status;
import org.springframework.data.domain.Sort;
import org.springframework.ui.Model;
import java.util.List;

import jakarta.servlet.http.HttpSession;

@Controller
public class GeneralController {

	@Autowired
	GeneralService generalService;
	
	@Autowired
	ProductRepository productRepository;

	@GetMapping("/")
	public String loadHome(Model model) {
		List<Product> products = productRepository.findByStatus(Status.APPROVED, Sort.by("name").ascending());
		model.addAttribute("products", products);
		return "index.html";
	}

	@GetMapping("/login")
	public String loadLogin() {
		return "login.html";
	}

	@PostMapping("/login")
	public String login(@RequestParam("email") String email, @RequestParam("password") String password,
			HttpSession session) {
		return generalService.login(email, password, session);
	}

	@GetMapping("/logout")
	public String logout(HttpSession session) {
		return generalService.logout(session);
	}
}

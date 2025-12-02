package com.example.demo.RestController;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api")
public class helloWorldController{

    @GetMapping("/helloWorld")
    public String getHelloWorld(){
        return "hello World";
    }
}
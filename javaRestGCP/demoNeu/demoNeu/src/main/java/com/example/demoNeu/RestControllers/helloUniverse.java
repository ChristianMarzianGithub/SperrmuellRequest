package com.example.demoNeu.RestControllers;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api")
public class helloUniverse {
    
    @GetMapping("/helloUniverse")
    public String gethelloString(){
        return "hello Universe";
    }
}
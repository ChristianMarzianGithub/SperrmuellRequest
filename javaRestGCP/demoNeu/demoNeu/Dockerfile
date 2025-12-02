# Stage 1: Build the Application
# Use a full JDK image (like Eclipse Temurin) for compilation
# This image includes a JDK (usually Temurin) AND the Maven tool
FROM maven:3.9.5-eclipse-temurin-21-alpine AS builder

# Set the working directory inside the container
WORKDIR /app

# Copy the Maven pom file and download dependencies. This step is cached 
# unless the pom.xml changes, speeding up subsequent builds.
COPY pom.xml .
RUN mvn dependency:resolve

# Copy the rest of the source code
COPY src ./src

# Build the project. The spring-boot:repackage goal creates the executable JAR
# in the 'target' folder.
RUN mvn package -DskipTests

# Stage 2: Create the Final Runtime Image
# Use a lightweight JRE image for the final container. 
# This image is significantly smaller than the full JDK image.
FROM eclipse-temurin:21-jre-alpine

# Set the working directory
WORKDIR /app

# The application runs on port 8080 by default
EXPOSE 8081

# Copy the final executable JAR from the 'builder' stage's target directory
# *Note: Adjust the JAR name 'demo-0.0.1-SNAPSHOT.jar' to match your project's artifactId and version.*
COPY --from=builder /app/target/demoNeu-0.0.1-SNAPSHOT.jar app.jar

# Run the application
ENTRYPOINT ["java", "-jar", "app.jar"]
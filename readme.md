# Kong API Gateway

A comprehensive Kong API Gateway configuration repository with production-ready plugins and configurations.

## Overview

This repository contains configurations, examples, and documentation for deploying and managing Kong API Gateway - a cloud-native, platform-agnostic, scalable API Gateway built for hybrid and multi-cloud environments.

## Features

- **High Performance**: Built on NGINX and OpenResty for low-latency API management
- **Plugin Architecture**: Extensive plugin ecosystem for authentication, security, traffic control, and more
- **Scalable**: Horizontally scalable to handle any traffic volume
- **Cloud Native**: Kubernetes-native with native service discovery
- **Database Options**: PostgreSQL or DB-less (declarative) mode

## Prerequisites

- Docker and Docker Compose (for local development)
- PostgreSQL 9.5+ (if using database mode)
- Kubernetes cluster (for production deployment)
- Kong Gateway 3.x or higher

## Quick Start

### Using Docker Compose

```bash
# Clone the repository
git clone https://github.com/yourusername/kongapigateway.git
cd kongapigateway

# Start Kong with PostgreSQL
docker-compose up -d

# Verify Kong is running
curl -i http://localhost:8001/
```

### Using Kubernetes

```bash
# Install Kong using Helm
helm repo add kong https://charts.konghq.com
helm repo update
helm install kong kong/kong -f values.yaml
```

## Plugins Configuration

This repository includes configurations for 20 essential Kong plugins:

### Authentication & Authorization

1. **Key Authentication** - Secure your APIs with API key validation
2. **JWT** - JSON Web Token authentication and verification
3. **OAuth 2.0** - Complete OAuth 2.0 authentication flow
4. **Basic Authentication** - Simple username/password authentication
5. **LDAP Authentication** - Integrate with LDAP/Active Directory
6. **OpenID Connect** - OIDC authentication support

### Security

7. **Rate Limiting** - Control traffic rates per consumer or credential
8. **IP Restriction** - Whitelist or blacklist IPs for access control
9. **ACL (Access Control List)** - Fine-grained access control
10. **Bot Detection** - Identify and block bot traffic
11. **CORS** - Enable Cross-Origin Resource Sharing

### Traffic Control

12. **Request Size Limiting** - Limit request body sizes
13. **Response Rate Limiting** - Control response traffic rates
14. **Request Termination** - Terminate requests with custom responses
15. **Proxy Cache** - Cache backend responses for improved performance

### Transformation

16. **Request Transformer** - Modify request headers, body, and querystrings
17. **Response Transformer** - Transform response data before sending to clients

### Logging & Monitoring

18. **File Log** - Write request/response data to log files
19. **HTTP Log** - Send logs to HTTP servers
20. **Prometheus** - Export metrics in Prometheus format

## Plugin Examples

### Rate Limiting

```bash
curl -X POST http://localhost:8001/services/{service}/plugins \
  --data "name=rate-limiting" \
  --data "config.minute=100" \
  --data "config.policy=local"
```

### JWT Authentication

```bash
curl -X POST http://localhost:8001/services/{service}/plugins \
  --data "name=jwt"
```

### CORS

```bash
curl -X POST http://localhost:8001/services/{service}/plugins \
  --data "name=cors" \
  --data "config.origins=*" \
  --data "config.methods=GET,POST,PUT,DELETE" \
  --data "config.headers=Accept,Authorization,Content-Type"
``````

### Database Mode vs DB-less Mode

**Database Mode**: Uses PostgreSQL for storing configurations. Best for multi-node deployments.

**DB-less Mode**: Uses declarative configuration files (kong.yml). Best for immutable infrastructure.

## API Endpoints

- **Admin API**: `http://localhost:8001` - Management and configuration
- **Proxy**: `http://localhost:8000` - Public API gateway endpoint
- **Admin API (HTTPS)**: `https://localhost:8444`
- **Proxy (HTTPS)**: `https://localhost:8443`

## Monitoring

Access Kong metrics at:
```bash
curl http://localhost:8001/metrics
```

## Best Practices

1. **Use DB-less mode** for cloud-native deployments
2. **Enable rate limiting** on all public APIs
3. **Implement authentication** at the gateway level
4. **Use circuit breakers** to prevent cascading failures
5. **Enable logging plugins** for observability
6. **Implement CORS** for web applications
7. **Use proxy caching** to reduce backend load
8. **Configure health checks** for all upstream services

## Troubleshooting

### Check Kong Status
```bash
curl -i http://localhost:8001/status
```

### View Logs
```bash
docker logs kong-gateway
```

### Database Migrations
```bash
docker exec -it kong kong migrations bootstrap
```

## Resources

- [Kong Official Documentation](https://docs.konghq.com/)
- [Kong Plugin Hub](https://docs.konghq.com/hub/)
- [Kong Community](https://discuss.konghq.com/)
- [Kong GitHub](https://github.com/Kong/kong)


**Made with ❤️ for API Management**
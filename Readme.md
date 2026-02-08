# GenAI Application on Amazon EKS

This repository demonstrates deploying a containerized GenAI-style API on Amazon EKS using Docker, Amazon ECR, and Kubernetes.

## Tech Stack
- Docker (multi-arch builds using buildx)
- Amazon ECR
- Amazon EKS (eksctl)
- Kubernetes (Deployment, Service, LoadBalancer)
- FastAPI + Uvicorn
- PyTorch (CPU)

## Architecture
Client → AWS LoadBalancer → EKS Pods → FastAPI Application

## Deployment Overview
1. Build Docker image locally
2. Push image to Amazon ECR
3. Create EKS cluster using eksctl
4. Deploy app using Kubernetes manifests
5. Expose via LoadBalancer service
6. Test using external endpoint

## Real-World Issues Encountered
- ECR image pull failures (IAM node role permissions)
- ARM vs amd64 mismatch on Apple Silicon
- Pod scheduling and memory constraints
- CrashLoopBackOff due to OOMKilled in ML workloads

Clusters were deleted after testing to avoid costs.

# EKS Debugging Notes

## 1. ErrImagePull
**Cause:** NodeInstanceRole lacked ECR permissions  
**Fix:** Attach AmazonEC2ContainerRegistryReadOnly policy

## 2. no match for platform in manifest
**Cause:** ARM image built on Apple Silicon  
**Fix:** docker buildx build --platform linux/amd64 --push

## 3. Pending Pods / Insufficient Memory
**Cause:** Node and pod memory too small  
**Fix:** Adjust resource requests/limits or node type

## 4. CrashLoopBackOff / OOMKilled
**Cause:** ML model exceeded available memory  
**Fix:** Increase memory or optimize model loading

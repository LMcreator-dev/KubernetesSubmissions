# Todo app

Servidor web en Python. Al arrancar, muestra el puerto en los logs.
La variable de entorno `PORT` permite elegir el puerto. Por defecto usa `8080`.

## Desplegar en Kubernetes

Desde la carpeta `todo-app`, con el clúster `k3s-default` en marcha:

```bash
docker build -t todo-app:1.2 .
k3d image import todo-app:1.2 -c k3s-default
kubectl create deployment todo-app --image=todo-app:1.2
kubectl set env deployment/todo-app PORT=8081
kubectl rollout status deployment/todo-app
kubectl logs deployment/todo-app
```

La salida esperada es `Server started in port 8081`.
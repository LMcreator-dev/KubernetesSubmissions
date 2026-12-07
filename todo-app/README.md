# Todo app

Servidor web en Python que devuelve una página HTML al recibir `GET /`.
El Deployment usa el puerto `8081`. Traefik dirige la ruta `/` al Service
`todo-app-svc`, de tipo `ClusterIP`.

## Desplegar en Kubernetes

Desde la carpeta `todo-app` en Ubuntu, selecciona el contexto
`k3d-k3s-default`. Si la imagen `todo-app:1.5` falta en el clúster,
impórtala con `k3d image import todo-app:1.5 -c k3s-default`. Si tampoco
existe en Docker, constrúyela primero con `docker build -t todo-app:1.5 .`.

```bash
kubectl apply -f manifests/deployment.yaml
kubectl rollout status deployment/todo-app
kubectl apply -f manifests/service.yaml -f manifests/ingress.yaml
kubectl get service/todo-app-svc ingress/todo-app-ingress
```

## Comprobar el acceso

Si k3d publica el puerto HTTP del balanceador en `8081` de Ubuntu, prueba
`curl -i http://127.0.0.1:8081/` y reenvía `8081` en VS Code Remote SSH
para abrir la página desde Windows.

Si no hay un puerto HTTP publicado, deja abierto en Ubuntu el reenvío al
controlador Traefik:

```bash
kubectl -n kube-system port-forward service/traefik 17017:80
```

En otra terminal de Ubuntu, prueba `curl -i http://127.0.0.1:17017/`.
En Windows, abre en el navegador la dirección que aparece para `17017` en
la pestaña **Puertos** de VS Code Remote SSH. Usa `http://` y la ruta `/`.

La respuesta esperada es `HTTP 200` y una página con el título `Todo App`
y el mensaje `La aplicación está funcionando en Kubernetes.`
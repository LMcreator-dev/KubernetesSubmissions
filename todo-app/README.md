# Todo app

Servidor web en Python que devuelve una página HTML al recibir `GET /`.
La variable de entorno `PORT` configura el puerto. El Deployment usa `8081`.

## Desplegar en Kubernetes

Desde la carpeta `todo-app` en Ubuntu, selecciona el contexto
`k3d-k3s-default`. Si la imagen `todo-app:1.5` aún no está disponible en
Docker, constrúyela con `docker build -t todo-app:1.5 .`. Si falta en el
clúster, impórtala con `k3d image import todo-app:1.5 -c k3s-default`.

```bash
kubectl apply -f manifests/deployment.yaml
kubectl rollout status deployment/todo-app
kubectl apply -f manifests/service.yaml
kubectl get service todo-app-svc
```

El Service `todo-app-svc` expone el NodePort `30080` y dirige el tráfico al
puerto `8081` de los pods con la etiqueta `app: todo-app`.

## Comprobar el acceso

Si k3d publica `8082` en Ubuntu hacia el NodePort `30080`, comprueba la
respuesta con `curl -i http://127.0.0.1:8082/`. Para abrir la página en
Windows, reenvía el puerto remoto `8082` desde la pestaña **Puertos** de
VS Code Remote SSH y abre la dirección reenviada.

Si no hay un puerto publicado en Ubuntu, consulta la IP del nodo y prueba
el NodePort directamente desde la VM:

```bash
NODE_IP=$(docker inspect -f '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' k3d-k3s-default-server-0)
curl -i "http://${NODE_IP}:30080/"
```

En Windows puedes abrir un túnel SSH desde el puerto local `8082` hasta
`IP_DEL_NODO:30080`, usando el mismo destino SSH que en VS Code.

La respuesta esperada es `HTTP 200` y una página con el título `Todo App`
y el mensaje `La aplicación está funcionando en Kubernetes.`
# Todo app

Servidor web en Python que devuelve una página HTML al recibir `GET /`.
La variable de entorno `PORT` configura el puerto. El Deployment usa `8081`.

## Desplegar en Kubernetes

Desde la carpeta `todo-app` en Ubuntu, con el clúster `k3s-default` activo:

```bash
kubectl config current-context
docker build -t todo-app:1.5 .
k3d image import todo-app:1.5 -c k3s-default
kubectl apply -f manifests/deployment.yaml
kubectl rollout status deployment/todo-app
```

El contexto esperado es `k3d-k3s-default`. Si la imagen de esta versión ya
está importada en el clúster, puedes aplicar el manifiesto directamente.

## Comprobar en el navegador

En Ubuntu, ejecuta y deja abierto este comando:

```bash
kubectl port-forward deployment/todo-app 3003:8081
```

En la ventana de VS Code conectada por Remote SSH, abre la pestaña **Puertos**
y reenvía el puerto remoto `3003`. Abre en el navegador de Windows la
**Dirección reenviada**. Debes ver el título `Todo App` y el mensaje
`La aplicación está funcionando en Kubernetes.`
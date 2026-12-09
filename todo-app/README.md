# Todo app

`GET /` muestra una página con una imagen de Lorem Picsum.
`GET /image.jpg` sirve la foto desde `/data/image.jpg`. La primera
petición descarga la imagen y la aplicación la reutiliza durante diez
minutos. La foto y su fecha de modificación quedan en el volumen
persistente. Si falla una actualización, se conserva la foto anterior.

## Desplegar en Kubernetes

Desde la raíz del repositorio en Ubuntu, selecciona el contexto
`k3d-k3s-default` y prepara el almacenamiento:

```bash
docker exec k3d-k3s-default-agent-0 mkdir -p /tmp/kube/todo-image
kubectl apply -f storage/todo-image-pv.yaml
kubectl -n default apply -f storage/todo-image-pvc.yaml
kubectl -n default get pvc todo-image-pvc
```

Cuando el PVC esté `Bound`, despliega desde la carpeta `todo-app`:

```bash
docker build -t todo-app:1.12 .
k3d image import todo-app:1.12 -c k3s-default --mode direct
kubectl -n default apply -f manifests/deployment.yaml
kubectl -n default rollout status deployment/todo-app
kubectl -n default apply -f manifests/service.yaml -f manifests/ingress.yaml
```

## Comprobar la caché

Reutiliza el reenvío a Traefik del laboratorio o arráncalo en Ubuntu:

```bash
kubectl -n kube-system port-forward service/traefik 17017:80
```

Abre `http://127.0.0.1:17017/`. Desde Windows, usa la dirección que muestra
**Puertos** en VS Code Remote SSH. La página debe mostrar una foto.

Descarga `/image.jpg` dos veces y compara los resultados con `sha256sum`.
Si reinicias el Deployment y vuelves a descargar antes de que caduque
la caché, el hash debe ser el mismo. Después de diez minutos, la primera
petición a `/image.jpg` intenta actualizar la foto.
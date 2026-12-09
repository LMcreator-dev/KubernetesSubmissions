# Log output

Un pod ejecuta dos contenedores. `status-writer` escribe una línea con la
hora UTC y un UUID cada cinco segundos en `/shared/status.txt`, dentro de
un `emptyDir`. `status-server` sirve esa línea en `GET /status` y añade el
total de peticiones a Ping-pong, leído de `/data/ping-count.txt`.

## Desplegar en Kubernetes

Desde la raíz del repositorio en Ubuntu, selecciona el contexto
`k3d-k3s-default` y usa el namespace `default`. Prepara el almacenamiento
compartido antes de desplegar cualquiera de las dos aplicaciones.

```bash
docker exec k3d-k3s-default-agent-0 mkdir -p /tmp/kube/log-ping
kubectl apply -f storage/persistentvolume.yaml
kubectl -n default apply -f storage/persistentvolumeclaim.yaml
kubectl -n default get pvc log-ping-pvc
```

El PVC debe aparecer como `Bound`. Desde la carpeta `log-output`:

```bash
docker build -t log-output:1.11 .
k3d image import log-output:1.11 -c k3s-default
kubectl -n default apply -f manifests/deployment.yaml
kubectl -n default rollout status deployment/log-output
kubectl -n default apply -f manifests/service.yaml -f manifests/ingress.yaml
```

## Comprobar el acceso

Despliega también [Ping-pong](../ping-pong/README.md). En Ubuntu, reutiliza
el reenvío a Traefik en `17017` o arráncalo en otra terminal:

```bash
kubectl -n kube-system port-forward service/traefik 17017:80
```

Consulta `http://127.0.0.1:17017/status`. Debes ver la hora, el UUID y una
segunda línea `Ping / Pongs: N`. Tras una petición a `/pingpong`, `/status`
debe mostrar una petición más. En Windows, usa la dirección que aparece
en **Puertos** de VS Code Remote SSH y añade `/status` con HTTP.
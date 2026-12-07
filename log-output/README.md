# Log output

Un pod ejecuta dos contenedores. `status-writer` genera un UUID al arrancar
y escribe una línea con la hora UTC y el UUID cada cinco segundos en
`/shared/status.txt`. `status-server` lee ese archivo y lo sirve en
`GET /status`. El archivo está en un volumen `emptyDir` que dura lo que
dura el pod.

## Desplegar en Kubernetes

Desde la carpeta `log-output` en Ubuntu, selecciona el contexto
`k3d-k3s-default` y usa la clase Ingress `traefik`.

```bash
docker build -t log-output:1.10 .
k3d image import log-output:1.10 -c k3s-default
kubectl apply -f manifests/deployment.yaml
kubectl rollout status deployment/log-output
kubectl apply -f manifests/service.yaml -f manifests/ingress.yaml
kubectl get pods -l app=log-output
kubectl logs deployment/log-output -c status-writer --tail=5
```

El pod nuevo debe aparecer como `2/2`. En los logs del escritor se
muestra una hora nueva cada cinco segundos con el mismo UUID.

## Comprobar el Ingress

Si k3d publica HTTP en el puerto `8081` de Ubuntu, prueba
`http://127.0.0.1:8081/status`. Si no hay un puerto HTTP publicado,
reutiliza el reenvío a Traefik en `17017` o arráncalo en Ubuntu:

```bash
kubectl -n kube-system port-forward service/traefik 17017:80
```

En otra terminal, ejecuta `curl -i http://127.0.0.1:17017/status`.
Para comprobarlo desde Windows, abre en el navegador la dirección que
aparece en **Puertos** de VS Code Remote SSH y añade `/status`. Usa HTTP.

La respuesta debe ser `200 OK` con la última línea escrita. Si esperas
más de cinco segundos, la hora debe avanzar y el UUID debe mantenerse
durante la ejecución del escritor.

El Ingress también define `/pingpong`. Para comprobar esa ruta en la
misma dirección que `/status`, despliega [Ping-pong](../ping-pong/README.md).
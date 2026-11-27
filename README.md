# Taller: Despliegue con Argo CD y Kubernetes (GitOps)

- `app/` — mini app web Flask (muestra el Pod que atiende y genera carga de CPU en `/stress`).
- `k8s/` — manifiestos sincronizados por Argo CD: `deployment.yml`, `service.yml`, `hpa.yml`.
- `argocd/application.yml` — definición de la Application de Argo CD (Automated Sync).

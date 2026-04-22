# kubernates-automated-rollback-system
Automated rollback system in Kubernetes using readiness probes and monitoring script to detect failures and restore stable deployments.

About the project :

This project shows how rollback can be handled automatically in Kubernetes when a deployment fails.

While working with Kubernetes, I noticed that it can detect failures using health checks, but it does not automatically roll back to the previous version. So I built a small system that monitors the deployment and triggers rollback when something goes wrong.


What i built :

Simple travel booking app usin FastAPI
Docker container for the application
Kubernetes deployment using Minikube
Readiness probe to detect failures
A monitoring script (auto-rollback.bat) to automatically rollback failed deployments

How i works :

Version-1 of the app runs normally
A watcher script keeps checking the deployment status
I deploy a broken Version-2
Kubernetes marks the new pods as not ready
The script detects the failure and runs rollback
The system goes back to the stable version

Key Learining :

Kubernetes does not rollback automatically by default.
It only stops bad deployments.

So I added a monitoring layer to make the rollback process automatic.


Files :

main.py → backend logic
deployment.yaml → Kubernetes deployment
Dockerfile → container setup
auto-rollback.bat → rollback script
index.html → frontend

Final Note :

This project helped me understand how real-world deployments handle failures and why automation is important in DevOps.
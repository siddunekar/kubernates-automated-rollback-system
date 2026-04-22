@echo off
echo Auto-rollback watcher is RUNNING...

:loop
kubectl rollout status deployment/travel-booking --timeout=10s >nul 2>&1
if errorlevel 1 (
    echo [%date% %time%] BAD DEPLOYMENT detected! Rolling back...
    kubectl rollout undo deployment/travel-booking
    echo [%date% %time%] Rollback complete.
    goto end
)
timeout /t 5 >nul
goto loop

:end
echo Watcher stopped after rollback.
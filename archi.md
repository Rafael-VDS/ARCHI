```
.
├── README.md
├── TIPS.md
├── charts
│   ├── common
│   │   ├── .helmignore
│   │   ├── Chart.yaml
│   │   ├── templates
│   │   │   ├── _deployment.yaml
│   │   │   ├── _helpers.yaml
│   │   │   └── _service.yaml
│   │   └── values.yaml
│   ├── fleetman-api-gateway
│   │   ├── .helmignore
│   │   ├── Chart.lock
│   │   ├── Chart.yaml
│   │   ├── charts
│   │   │   └── common-0.1.0.tgz
│   │   ├── templates
│   │   │   ├── deployment.yaml
│   │   │   └── service.yaml
│   │   └── values.yaml
│   ├── fleetman-mongodb
│   │   ├── .helmignore
│   │   ├── Chart.lock
│   │   ├── Chart.yaml
│   │   ├── charts
│   │   │   └── common-0.1.0.tgz
│   │   ├── templates
│   │   │   ├── deployment.yaml
│   │   │   ├── pvc.yaml
│   │   │   └── service.yaml
│   │   └── values.yaml
│   ├── fleetman-position-simulator
│   │   ├── Chart.lock
│   │   ├── Chart.yaml
│   │   ├── charts
│   │   │   └── common-0.1.0.tgz
│   │   ├── templates
│   │   │   └── deployment.yaml
│   │   └── values.yaml
│   ├── fleetman-position-tracker
│   │   ├── .helmignore
│   │   ├── Chart.lock
│   │   ├── Chart.yaml
│   │   ├── charts
│   │   │   └── common-0.1.0.tgz
│   │   ├── templates
│   │   │   ├── deployment.yaml
│   │   │   └── service.yaml
│   │   └── values.yaml
│   ├── fleetman-queue
│   │   ├── .helmignore
│   │   ├── Chart.lock
│   │   ├── Chart.yaml
│   │   ├── charts
│   │   │   └── common-0.1.0.tgz
│   │   ├── templates
│   │   │   ├── deployment.yaml
│   │   │   └── service.yaml
│   │   └── values.yaml
│   └── fleetman-webapp
│       ├── .helmignore
│       ├── Chart.lock
│       ├── Chart.yaml
│       ├── charts
│       │   └── common-0.1.0.tgz
│       ├── templates
│       │   ├── deployment.yaml
│       │   └── service.yaml
│       └── values.yaml
├── docker-compose.yaml
└── fleetman-umbrella
    ├── .helmignore
    ├── Chart.lock
    ├── Chart.yaml
    ├── charts
    │   ├── fleetman-api-gateway-1.0.0.tgz
    │   ├── fleetman-mongodb-1.0.0.tgz
    │   ├── fleetman-position-simulator-1.0.0.tgz
    │   ├── fleetman-position-tracker-1.0.0.tgz
    │   ├── fleetman-queue-1.0.0.tgz
    │   └── fleetman-webapp-1.0.0.tgz
    ├── templates
    │   ├── NOTES.txt
    │   ├── configmap.yaml
    │   └── secret.yaml
    └── values.yaml
```

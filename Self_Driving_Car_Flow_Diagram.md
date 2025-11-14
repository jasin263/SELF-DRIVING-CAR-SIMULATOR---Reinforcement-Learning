# Self-Driving Car Simulator - Detailed Flow Diagram

## System Overview Flow Diagram

```mermaid
graph TD
    A[Start] --> B[Initialize Environment]
    B --> C[Initialize RL Agent]
    C --> D[Initialize Car & Road]
    D --> E[Training Loop]
    E --> F[Reset Environment]
    F --> G[State Observation]
    G --> H[Action Selection]
    H --> I[Environment Step]
    I --> J[Reward Calculation]
    J --> K[State Transition]
    K --> L[Model Update]
    L --> M{Episode Done?}
    M -->|No| G
    M -->|Yes| N[Save Model]
    N --> O{Training Complete?}
    O -->|No| E
    O -->|Yes| P[Deploy Model]
    P --> Q[Playback Mode]
```

## Detailed Component Flow Diagram

### 1. Environment Layer (CarEnv)

```mermaid
graph LR
    A[CarEnv] --> B[State Space]
    A --> C[Action Space]
    A --> D[Reward Function]
    A --> E[Episode Termination]
    
    B --> B1[13 Sensor Distances]
    C --> C1[4 Discrete Actions]
    D --> D1[Multi-Factor Reward]
    E --> E1[Collision/Off-Road]
```

### 2. RL Agent Layer (DQN)

```mermaid
graph TD
    A[RL Agent] --> B[Policy Network]
    A --> C[Target Network]
    A --> D[Replay Buffer]
    A --> E[Training Loop]
    
    B --> B1[2-Layer MLP]
    C --> C1[Target Update]
    D --> D1[Experience Storage]
    E --> E1[Batch Training]
```

### 3. Car System Flow

```mermaid
graph TD
    A[Car System] --> B[Physics Engine]
    A --> C[Sensor System]
    A --> D[Rendering Engine]
    
    B --> B1[Position/Speed]
    C --> C1[13-Ray Sensors]
    D --> D1[Real-time Graphics]
```

### 4. Road System Flow

```mermaid
graph TD
    A[Road System] --> B[3-Lane Road]
    A --> C[Obstacle Generation]
    A --> D[Lane Markers]
    
    B --> B1[Left/Middle/Right]
    C --> C1[Dynamic Spawning]
    D --> D1[Moving Markers]
```

## Detailed Process Flow

### Training Process Flow
```mermaid
sequenceDiagram
    participant User
    participant Environment
    participant Agent
    participant Model
    
    User->>Environment: Initialize CarEnv()
    Environment->>Agent: Initialize DQN()
    loop Training Episodes
        Environment->>Agent: Reset()
        loop Steps per Episode
            Agent->>Environment: Get State()
            Environment->>Agent: Return sensor distances
            Agent->>Environment: Select Action()
            Environment->>Agent: Execute action
            Environment->>Agent: Return reward & next state
            Agent->>Model: Update Q-network
        end
        Model->>User: Save checkpoint
    end
```

### Inference Process Flow
```mermaid
sequenceDiagram
    participant User
    participant Model
    participant Environment
    
    User->>Model: Load trained model
    loop Playback Episodes
        Environment->>Model: Get current state
        Model->>Environment: Predict action
        Environment->>Model: Execute action
        Environment->>User: Display visualization
    end
```

## Data Flow Diagram

### Input-Output Flow
```mermaid
graph LR
    A[Input] --> B[Processing]
    B --> C[Output]
    
    A --> A1[Sensor Data]
    A --> A2[Previous State]
    A --> A3[Action History]
    
    B --> B1[State Processing]
    B --> B2[Policy Evaluation]
    B --> B3[Reward Calculation]
    
    C --> C1[Next Action]
    C --> C2[Updated State]
    C --> C3[Performance Metrics]
```

## System Architecture Diagram

### High-Level Architecture
```mermaid
graph TB
    subgraph "User Interface"
        UI[Main Menu]
        UI --> Play[Play Mode]
        UI --> Train[Training Mode]
    end
    
    subgraph "Core System"
        Core[RL Engine]
        Core --> Env[Environment]
        Core --> Agent[Agent]
        Core --> Model[Model Management]
    end
    
    subgraph "Data Layer"
        Data[Data Storage]
        Data --> Checkpoints[Checkpoints]
        Data --> Logs[Training Logs]
        Data --> Metrics[Performance Metrics]
    end
```

## Detailed Component Interaction Flow

### 1. Environment Initialization Flow
```mermaid
flowchart TD
    Start --> InitCar[Initialize Car]
    InitCar --> InitRoad[Initialize Road]
    InitRoad --> InitSensors[Initialize Sensors]
    InitSensors --> InitAgent[Initialize Agent]
    InitAgent --> Ready[Environment Ready]
```

### 2. Training Loop Flow
```mermaid
flowchart TD
    Start --> Reset[Reset Environment]
    Reset --> Observe[Get State]
    Observe --> Decide[Select Action]
    Decide --> Execute[Execute Action]
    Execute --> Reward[Calculate Reward]
    Reward --> NextState[Get Next State]
    NextState --> Update[Update Model]
    Update --> Check{Episode Done?}
    Check -->|No| Observe
    Check -->|Yes| Save[Save Checkpoint]
```

### 3. Model Deployment Flow
```mermaid
flowchart TD
    Start --> LoadModel[Load Trained Model]
    LoadModel --> Initialize[Initialize Environment]
    Initialize --> Loop[Main Loop]
    Loop --> GetState[Get Current State]
    GetState --> Predict[Predict Action]
    Predict --> Execute[Execute Action]
    Execute --> Display[Display Visualization]
    Display --> Loop
```

## Technical Architecture Flow

### System Components Interaction
```mermaid
graph TB
    subgraph "Frontend"
        UI[User Interface]
        Visual[Visualization]
    end
    
    subgraph "Backend"
        Engine[RL Engine]
        Env[Environment]
        Agent[Agent]
    end
    
    subgraph "Data Layer"
        Storage[Storage]
        Checkpoints[Checkpoints]
    end
    
    UI --> Engine
    Engine --> Env
    Engine --> Agent
    Engine --> Storage
    Visual --> Engine
```

## Process Flow Summary

### Complete System Flow
```mermaid
graph TD
    A[Start] --> B[Initialize]
    B --> C[Training]
    C --> D[Evaluation]
    D --> E[Deployment]
    
    B --> B1[Setup Environment]
    B --> B2[Setup Agent]
    
    C --> C1[Collect Experience]
    C --> C2[Train Model]
    C --> C3[Evaluate Performance]
    
    D --> D1[Test Model]
    D --> D2[Validate Results]
    
    E --> E1[Deploy Model]
    E --> E2[Monitor Performance]

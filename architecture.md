subgraph "Infrastructure"
    DNS(DNS) -- "2. Resolves to LB IP" --> LB(Load Balancer)
    LB -- "3. Distributes Traffic" --> App(Web App Servers<br/>PERN Admin)
end

subgraph "Application & AI Layer"
    App -- "4. Processes Request" --> LLaMA(LLaMA Model<br/>Generative AI)
    App -- " " --> STT(Speech-to-Text)
    LLaMA -- "5. Queries" --> VDB(Vector DB)
    STT -- " " --> VDB
    App -- "6. Interacts with" --> GPU(GPU Compute Units<br/>Auto-scaling)
    LLaMA -- " " --> GPU
end

subgraph "Data & Storage"
    App -- "7. Reads/Writes" --> DB(PostgreSQL Database)
    App -- " " --> Storage(Storage Bucket<br/>S3/GCS)
end

subgraph "Operations"
    App -- "8. Sends Metrics" --> NR(New Relic<br/>Monitoring)
    GPU -- " " --> NR
    DB -- "9. Backed up" --> Backup(Regular Backup)
    Storage -- " " --> Backup
    Backup -- "10. Replicated to" --> DR(Disaster Recovery<br/>Australia Zone)
end

subgraph "Content Delivery"
    App -- "11. Serves Static Assets Via" --> CDN
    CDN(CDN) -- "12. Delivers Content to" --> User
end

style User fill:#cde4f5
style DNS fill:#fef9e7
style LB fill:#f5cba7
style App fill:#f8d7da
style LLaMA fill:#d4edda
style STT fill:#d4edda
style VDB fill:#d1f2eb
style DB fill:#e5e7e9
style Storage fill:#e5e7e9
style GPU fill:#fdebd0
style NR fill:#f5b7b1
style Backup fill:#d6eaf8
style DR fill:#ff0000,color:#fff
style CDN fill:#fef9e7

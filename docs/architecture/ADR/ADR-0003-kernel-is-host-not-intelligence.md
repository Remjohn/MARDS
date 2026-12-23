# ADR-0003 — Kernel Is the Host, Not the Intelligence

- **Status:** Proposed
- **Decision:** Treat the kernel as the application motherboard: bootstrap, validate and connect plugins, manage lifecycle and mediate execution. Keep domain intelligence in owned modules and plugins.
- **Rationale:** Reuse the existing host if contract and integration evidence support it; do not rebuild a proven execution substrate or assume the current `KernelPluginHost` is production-integrated.
- **Consequences:** Initial implementation work is a host compatibility proof and contract test, not a blanket kernel rewrite. The metadata registry in this bootstrap is not a production plugin runtime.

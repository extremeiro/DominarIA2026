# Registro de fuentes del proyecto

> Documento de trabajo editorial. Complementa la sección 8.6 de la Guía Editorial (referencias) y la regla 6 del Project Charter (documentación oficial y bibliografía verificable).
> Versión 0.1 · 2026-12-08 · Estado: catálogo propuesto, verificación en curso.

## 1. Niveles de confianza

Una fuente fiable no sirve para todo. La documentación de Microsoft es la mejor referencia para configurar Microsoft Foundry; una universidad explica con más rigor los fundamentos de las redes neuronales.

| Nivel | Tipo de fuente | Ejemplos | Uso en el libro |
|---|---|---|---|
| A1 | Organismos oficiales y estándares | NIST, ISO, ENISA, UE | Seguridad, gobierno y cumplimiento |
| A2 | Documentación primaria de fabricante | Microsoft, AWS, Google, NVIDIA, OpenAI, Anthropic | Implementación y funcionamiento de productos |
| A3 | Universidades e investigación | Stanford, MIT, Berkeley, Harvard | Fundamentos científicos |
| A4 | Documentación de proyectos | PyTorch, Hugging Face, scikit-learn | Desarrollo y experimentación (laboratorios) |
| B1 | Formación especializada | DeepLearning.AI, fast.ai | Aprendizaje guiado |
| B2 | Comunidad técnica reconocida | Kaggle, foros técnicos, repositorios | Experiencia práctica y resolución de problemas |
| C | Publicaciones divulgativas | Blogs, revistas, manuales introductorios | Descubrimiento y contexto; no se citan como respaldo |

**Regla de validación.** Las afirmaciones críticas sobre seguridad, permisos, licencias, arquitectura y capacidades de productos se verifican siempre con fuentes de nivel A1 o A2. La reputación de una fuente no garantiza que todo su contenido esté vigente o libre de errores.

**Cómo se citan.**

- Artículos, libros y estándares → **📚 Bibliografía** (autor–año).
- Cursos, rutas formativas y documentación de producto → **📖 Documentación oficial** (URL canónica + fecha de consulta). Cambian de nombre y se retiran con frecuencia: en 2026 se retiraron el examen AI-900 de Microsoft, varios cursos de la ruta NCA-GENL de NVIDIA y AWS Jam Journeys.
- arXiv: prepublicaciones sin revisión por pares. Se usan para descubrir avances, no como prueba de que una conclusión está verificada.

**Estado de verificación.**

- ✅ URL abierta o confirmada en documentación primaria (fecha indicada).
- 🔎 Existencia confirmada por búsqueda; falta abrir la página y anotar la URL canónica.
- ⏳ Pendiente.

## 2. Fabricantes (A2)

| ID | Fuente | Recursos principales | Especialización | Capítulos | Estado |
|---|---|---|---|---|---|
| F01 | Microsoft Learn | [AI concepts](https://learn.microsoft.com/training/paths/ai-concepts/) · [Develop generative AI apps](https://learn.microsoft.com/training/paths/develop-generative-ai-apps/) · [Develop AI agents on Azure](https://learn.microsoft.com/training/paths/develop-ai-agents-azure/) · [AI-901 study guide](https://learn.microsoft.com/credentials/certifications/resources/study-guides/ai-901) · [AI security en el Security Adoption Framework](https://learn.microsoft.com/security/saf/foundations/ai-security-governance) | Azure, Foundry, Copilot, agentes, identidad, seguridad y protección del dato | 1–2, 5, 8, 13–14, 20, 26, 30 | ✅ 2026-12-08 |
| F02 | Amazon Web Services | Skill Builder (planes para desarrolladores y para responsables de decisión) · [New to AI](https://aws.amazon.com/ai/learn/new-to-ai) · Agentic AI Technical Learning Plan · Generative AI Security Scoping Matrix | Bedrock, SageMaker, AgentCore, responsabilidad compartida | 20, 24, 26, 29 | 🔎 |
| F03 | Google y Google Cloud | [Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course) · Google Skills (rutas de IA generativa) · Secure AI Framework (SAIF) | ML, Gemini, Vertex AI, MLOps, evaluación, seguridad | 1–2, 12, 21, 24, 29 | 🔎 |
| F04 | NVIDIA Deep Learning Institute | [DLI](https://learn.nvidia.com) · [Certificaciones de IA generativa](https://www.nvidia.com/en-us/learn/certification/generative-ai-llm-professional/) · Generative AI Teaching Kit | GPU, CUDA, NIM, NeMo, inferencia y despliegue | 2, 20–21 | 🔎 |
| F05 | Cisco | [Networking Academy](https://www.cisco.com/site/us/en/learn/training-certifications/training/netacad/index.html) (*Introduction to Modern AI*) · [AI Workforce Consortium — recomendaciones](https://www.cisco.com/site/m/ai-workforce-consortium/learning-recommendations.html) | Redes e infraestructura para IA, ciberseguridad, perfiles profesionales | 1, 3, 25–26 | 🔎 |
| F06 | IBM SkillsBuild | *Artificial Intelligence Fundamentals* (6 cursos, ~10 h, credencial) · catálogo en español | Fundamentos, NLP, ética, aplicaciones empresariales | 3, 23, 28 | 🔎 |
| F07 | OpenAI | OpenAI Academy · guías de desarrollo · *Building agents* | APIs, tool calling, agentes, evaluación, guardrails | 2, 5, 12, 14 | ⏳ |
| F08 | Anthropic | [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) · *Building effective agents* · [guía de prompt engineering](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) | Diseño de agentes, orquestación, herramientas, memoria y contexto | 4–5, 8, 14, 17 | 🔎 |

El catálogo del AI Workforce Consortium (F05) reúne más de 200 recomendaciones de formación para 50 perfiles profesionales, aportadas por sus miembros (entre ellos Microsoft, Google, IBM, Intel y SAP) o tomadas de universidades y otras organizaciones reconocidas. La página se carga de forma dinámica; hay que comprobar en el navegador qué proveedores incluye.

## 3. Universidades (A3)

Línea independiente de los fabricantes, para los principios que siguen vigentes aunque cambien los productos. Se usan lecciones y ejercicios concretos, no asignaturas completas. Algunos materiales y evaluaciones están restringidos a estudiantes matriculados.

| ID | Institución y recurso | Materia | Nivel | Capítulos | Estado |
|---|---|---|---|---|---|
| F09 | Harvard — CS50 AI with Python | IA clásica, lógica, búsqueda, aprendizaje | Inicial-intermedio | 1, laboratorios | ⏳ |
| F10 | Stanford — CS229 Machine Learning | Fundamentos matemáticos de ML | Avanzado | 1, 21 | ⏳ |
| F11 | Stanford — CS224N | NLP, redes neuronales y LLM | Avanzado | 2 | ⏳ |
| F12 | Stanford — CS336 | Construcción de modelos de lenguaje | Avanzado | 2 | ⏳ |
| F13 | MIT — Introduction to Deep Learning | Arquitecturas neuronales | Intermedio | 1–2 | ⏳ |
| F14 | UC Berkeley — CS188 | IA clásica, planificación e inferencia | Intermedio | 1 | ⏳ |

## 4. Formación y comunidad técnica (B1–B2, A4)

| ID | Fuente | Uso | Nivel | Capítulos | Estado |
|---|---|---|---|---|---|
| F15 | DeepLearning.AI | ML, deep learning, RAG, agentes, evaluación | B1 | 5, 8, 12, 14 | ⏳ |
| F16 | [Hugging Face Learn](https://huggingface.co/learn) | Curso de LLM, curso de agentes, Transformers | A4 / B1 | 2, 14, 20 | 🔎 |
| F17 | fast.ai — Practical Deep Learning for Coders | Deep learning práctico con PyTorch | B1 | 21, laboratorios | ⏳ |
| F18 | Kaggle Learn | Python, pandas, ML; notebooks y datasets | B2 | 21, laboratorios | ⏳ |
| F19 | Full Stack Deep Learning — LLM Bootcamp | Ciclo completo de aplicaciones de IA | B1 | 20, 27 | ⏳ |

Estas fuentes coinciden con las que más se recomiendan en comunidades especializadas como r/learnmachinelearning. Es una señal cualitativa de utilidad, no una clasificación rigurosa de popularidad, y no se cita en el libro.

### 4.1 Documentación técnica de consulta (A4)

Base de los laboratorios y procedimientos de desarrollo.

| ID | Fuente | Función |
|---|---|---|
| F20 | Python | Programación |
| F21 | NumPy | Cálculo numérico |
| F22 | pandas | Tratamiento de datos |
| F23 | scikit-learn | ML clásico |
| F24 | PyTorch | Deep learning |
| F25 | Hugging Face Transformers | Modelos y Transformers |
| F26 | [Model Context Protocol](https://modelcontextprotocol.io) | Integración de herramientas y recursos (ya citado en el cap. 2) |
| F27 | MLflow | Gestión y evaluación de experimentos |
| F28 | OpenTelemetry | Observabilidad |
| F29 | ONNX Runtime | Inferencia y portabilidad |

## 5. Seguridad, gobierno y cumplimiento (A1 salvo indicación)

Cubre tanto la seguridad de los sistemas de IA (*Security for AI*) como el uso de la IA en ciberseguridad (*AI for Security*).

| ID | Fuente | Área | Capítulos | Estado |
|---|---|---|---|---|
| F30 | NIST AI RMF 1.0 (NIST AI 100-1) | Gestión integral del riesgo | 28, 30 | ⏳ |
| F31 | [NIST AI 600-1 — Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf) (jul. 2024) | 12 riesgos de IA generativa, 200+ acciones | 28, 30 | 🔎 |
| F32 | [NIST AI 100-2e2025](https://nvlpubs.nist.gov/nistpubs/ai/nist.ai.100-2e2025.pdf) (mar. 2025) | Adversarial ML: taxonomía de ataques y mitigaciones | 29 | 🔎 |
| F33 | OWASP Machine Learning Security Top 10 | Seguridad de modelos de ML | 29 | ⏳ |
| F34 | [OWASP GenAI Security Project — Top 10 for LLM Applications 2026](https://genai.owasp.org/announcement/owasp-genai-security-project-unveils-2026-top-10-for-llm-applications-new-agent-control-standard-and-sponsors-as-community-tops-30000-members/) | Seguridad de aplicaciones con LLM; correspondencias con NIST, MITRE ATLAS y CWE | 15, 25, 29 | 🔎 |
| F35 | [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/2025/12/09/owasp-genai-security-project-releases-top-10-risks-and-mitigations-for-agentic-ai-security/) (dic. 2025; algunas fuentes la llaman «2026») | Seguridad de agentes (ASI01–ASI10) | 14, 29 | 🔎 |
| F36 | [MITRE ATLAS](https://atlas.mitre.org) | Tácticas y técnicas adversarias contra IA | 29 | 🔎 |
| F37 | ENISA — [Multilayer Framework for Good Cybersecurity Practices for AI](https://www.enisa.europa.eu/publications/multilayer-framework-for-good-cybersecurity-practices-for-ai) (FAICP, 2023) | Controles de ciberseguridad en tres capas | 28, 30 | 🔎 |
| F38 | ISO/IEC 42001 | Sistemas de gestión de IA | 28, 30 | ⏳ |
| F39 | ISO/IEC 23894 | Gestión de riesgos de IA | 28 | ⏳ |
| F40 | Reglamento (UE) 2024/1689 — AI Act | Regulación europea | 15, 28 | ⏳ |
| F41 | [OWASP MCP Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html) | Seguridad de integraciones MCP | 13, 29 | 🔎 |
| F42 | Microsoft Purview — seguridad y gobierno del dato para IA | Protección del dato | 15, 30 | ⏳ (A2) |
| F43 | Microsoft 365 — administración y seguridad de Copilot y agentes | Despliegue, identidad de agentes, monitorización | 26, 30 | ⏳ (A2) |

### 5.1 Novedades que afectan al contenido

- **OWASP Top 10 for LLM Applications 2026** (F34): sustituye a la edición 2025 como referencia de los capítulos 25 y 29.
- **OWASP Top 10 for Agentic Applications** (F35): referencia específica para los capítulos 14 y 29.
- **NIST SP 2400-102e2026** ([borrador público inicial](https://csrc.nist.gov/pubs/sp/2400-102/e2026/ipd), 9-11-2026; comentarios hasta el 18-12-2026): continúa la serie AI 100-2 y se centra en ataques a sistemas agénticos. Es un borrador. Hasta su versión final se cita F32 (versión definitiva de 2025) y el borrador solo como tendencia, en el capítulo 31.
- **AI security en el Microsoft Security Adoption Framework** (F01): arquitectura, límites de confianza, mínimo privilegio y supervisión de agentes. Microsoft lo plantea como parte del SAF, no como un marco independiente.
- **OWASP MCP Security Cheat Sheet** (F41): autorización, herramientas, aprobación de operaciones y límites de ejecución. También existe el proyecto OWASP MCP Top 10.

**Propuesta editorial (pendiente de decisión):** tratar la seguridad como disciplina transversal desde los primeros laboratorios, no solo en la Parte IX. Si se acepta, requiere una nota de versión en la Guía Editorial, porque el índice v1.0 está congelado.

## 6. Investigación y actualización continua

| ID | Fuente | Finalidad | Nivel |
|---|---|---|---|
| F44 | arXiv — cs.AI | Investigación emergente (sin revisión por pares) | A3* |
| F45 | NeurIPS | Redes neuronales y ML | A3 |
| F46 | ICML | Machine learning | A3 |
| F47 | ICLR | Deep learning y representaciones | A3 |
| F48 | ACL Anthology | NLP y modelos de lenguaje | A3 |
| F49 | Stanford HAI (AI Index) | Evolución, impacto y tendencias | A3 |
| F50 | Google Research | Investigación aplicada | A2/A3 |
| F51 | Microsoft Research | Investigación científica y tecnológica | A2/A3 |

\* Nivel efectivo C hasta que el artículo se publique con revisión por pares.

## 7. Uso en el manuscrito

| Capítulo | Fuentes incorporadas (2026-12-08) |
|---|---|
| 0 | F01 (AI concepts), F03 (ML Crash Course), F05 (NetAcad); convención de fuentes basada en §1 |
| 1 | F01 (AI concepts, AI-901: principios de IA responsable), F03 (módulo LLM), F31 (NIST AI 600-1) |
| 11 | F08 (AI Fluency), F40 (Reglamento (UE) 2024/1689, EUR-Lex), RGPD (EUR-Lex); Parasuraman, Sheridan y Wickens 2000, Bainbridge 1983, Parasuraman y Manzey 2010, Bastani 2025, Becker 2025 |
| 10 | F01 (customizing LLMs: experimentar e iterar), F03 (Google Prompting Essentials); Sharma et al. 2024, Du et al. 2024, Klein 2007, Xiong et al. 2024, Huang et al. 2024 |
| 9 | F01 (Copilot privacy, data protection and auditing, controls security and governance), F08 (Agent Skills), Linux Foundation (AAIF), agentskills.io; Polanyi 1966, Nonaka y Takeuchi 1995 |
| 8 | F08 (context engineering), F01 (prompt engineering, Microsoft 365 Copilot release notes, Copilot Notebooks); Liu et al. 2024 |
| 7 | F01 (Introduction to building AI agents), F02 (Bedrock AgentCore), F03 (Gemini models, Gemini Enterprise Agent Platform), F07 (models), F08 (models overview); HELM (Liang et al. 2023) y Chatbot Arena (Chiang et al. 2024). Sección 07.3 actualizable: revisar cada semestre |
| 6 | §1 (niveles A1–C, adaptados para el lector), F01 (AI-901, Azure AI Fundamentals), F49 (Stanford AI Index 2026); bibliografía: Wineburg y McGrew 2019, Caulfield y Wineburg 2023, Mitchell et al. 2019, Knowles 1984 |
| 5 | F01 (Prompt engineering techniques), F03 (Gemini prompt design strategies), F07 (prompt engineering, reasoning best practices, function calling), F08 (prompt engineering, structured outputs, define tools, writing tools for agents); bibliografía A3 del capítulo (13 artículos, de Brown 2020 a Huang 2024) |
| 4 | F01 (System message design, Prompt engineering techniques, .NET), F03 (Gemini prompt design strategies), F07 (OpenAI prompt engineering), F08 (Anthropic prompt engineering); Zheng et al. 2024 (A3) |
| 3 | F08 (AI Fluency, marco de Dakan y Feller); bibliografía A3 propia del capítulo (Ericsson 1993, Parasuraman y Manzey 2010, Dell'Acqua 2023, Brynjolfsson 2025, Bastani 2025, Lee 2025, Becker 2025) |
| 2 | F01 (Security Adoption Framework), F03 (módulo LLM), F08 (context engineering, building effective agents), F34 (LLM01:2026), F35 (ASI01), F41 (MCP Security Cheat Sheet) |

Las citas de los capítulos 0–2 marcadas «consultado 2026-12-08» se basan en la documentación de Microsoft Learn (consultada directamente) y en extractos de búsqueda para el resto. Antes de pasar los capítulos a revisión editorial hay que abrir cada URL y confirmar la redacción literal de F08, F31, F34, F35 y F41.

## 8. Pendientes

1. Abrir cada fuente 🔎/⏳, anotar la URL canónica y la fecha de consulta, y pasarla a ✅.
2. Trasladar las fuentes verificadas al Apéndice D (`manuscript/apendices/apendice-D-recursos-oficiales.md`) y a las secciones 📖 de cada capítulo.
3. Decidir sobre la propuesta de seguridad transversal (§5.1).

# Privacy and data flow

This document describes the code in this repository and its [tutorial site](#tutorial-site). A self-hosted instance's operator controls its deployment, logging, endpoint configuration, and access. It is not a promise about the public bot or a third-party deployment.

## What is sent

1. Telegram delivers a command, message text, chat metadata, user ID, and available language code to the bot.
2. For `/ask`, the bot sends the question and configured system instruction to the selected provider's `api_url`, along with the configured model parameters and API key.
3. The provider's answer is sent back through Telegram to the originating chat. In a group, other participants can see it.

The request payload does not explicitly include the Telegram user ID, username, or chat ID. Any identifying information typed into the question is still sent. Providers see the bot host's network address. A custom gateway receives the same content and key as a direct provider endpoint.

## Storage and logs

- There is no conversation database or persisted chat history. Each question is independent.
- The application retains user IDs and timestamps in memory for cooldown enforcement. Expired entries are removed when the next nonempty question is processed; stopping the process also clears them.
- Telegram updates and request/response data exist in process memory while handled. Framework internals may retain operational metadata.
- Application logs record startup, configuration failure categories, and request failure categories, not full prompts, answers, or keys. HTTP client INFO/DEBUG logs are suppressed by the normal entry point. However, Telegram framework startup errors or uncaught tracebacks may include a rejected bot token in a request URL; redact tokens before sharing or retaining such logs.
- The bot does not add analytics, browser cookies, or localStorage.

Hosting providers, reverse proxies, custom logging, Telegram, and LLM providers can have their own storage and retention policies. This application cannot erase their copies or guarantee their retention periods.

## Tutorial site

The [tutorial](https://doctorlai.github.io/llm-telegram-bot/) is a static page on GitHub Pages, separate from the bot. GitHub handles requests under its [privacy statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement). The page also loads two Google services, which receive your IP address, browser details, and the page address:

- **Google Analytics** uses cookies to count visits. Opt out with the [Google Analytics opt-out add-on](https://tools.google.com/dlpage/gaoptout).
- **Google AdSense** shows ads. Third-party vendors, including Google, use cookies to serve ads based on your prior visits to this and other websites. Google's advertising cookies enable it and its partners to serve ads based on those visits. Opt out of personalized advertising in [Google Ads Settings](https://adssettings.google.com/), or opt out of some third-party vendors' use of these cookies at [www.aboutads.info](https://www.aboutads.info/choices/).

See [how Google uses information from sites that use its services](https://policies.google.com/technologies/partner-sites).

## Your choices

Do not submit secrets or sensitive personal information unless you understand and accept the policies of Telegram, the operator, and the configured provider. Review the [Telegram privacy policy](https://telegram.org/privacy), [OpenAI privacy policy](https://openai.com/policies/privacy-policy/), or [xAI privacy policy](https://x.ai/legal/privacy-policy), as applicable.

Contact the instance operator for access, deletion, or deployment-specific privacy questions. Deleting a Telegram message or restarting the bot does not necessarily remove provider-side copies. Repository maintainers do not administer independently hosted instances.

For accidental credential disclosure or vulnerabilities, see [SECURITY.md](SECURITY.md).

# docs_index.py

DOCS = [
    # Core Platform Documentation
    {
        "name": "Slack Platform Documentation",
        "uri": "slack://docs/overview",
        "url": "https://docs.slack.dev",
    },
    {
        "name": "Slack Platform Quickstart",
        "uri": "slack://docs/quickstart",
        "url": "https://docs.slack.dev/quickstart",
    },
    {
        "name": "Slack Platform FAQ",
        "uri": "slack://docs/faq",
        "url": "https://docs.slack.dev/faq",
    },
    {
        "name": "Slack Web API overview",
        "uri": "slack://docs/web-api",
        "url": "https://docs.slack.dev/apis/web-api",
    },
    {
        "name": "Slack Events API overview",
        "uri": "slack://docs/events-api",
        "url": "https://docs.slack.dev/apis/events-api",
    },
  
    # APIs and Reference Methods
    {
        "name": "Slack Web API",
        "uri": "slack://docs/api/web",
        "url": "https://api.slack.com/web",
    },
    {
        "name": "Slack Events API",
        "uri": "slack://docs/api/events",
        "url": "https://api.slack.com/events-api",
    },
    {
        "name": "Slack Platform API Reference",
        "uri": "slack://docs/reference/methods",
        "url": "https://docs.slack.dev/reference/methods",
    },

    # Messages Documentation
    {
        "name": "Unfurling links in messages",
        "uri": "slack://docs/messaging/unfurling-links-in-messages",
        "url": "https://docs.slack.dev/messaging/unfurling-links-in-messages",
    },
    {
        "name": "Designing metadata event schema",
        "uri": "slack://docs/messaging/message-metadata/designing-metadata-event-schema",
        "url": "https://docs.slack.dev/messaging/message-metadata/designing-metadata-event-schema",
    },
    {
        "name": "Retrieving messages",
        "uri": "slack://docs/messaging/retrieving-messages",
        "url": "https://docs.slack.dev/messaging/retrieving-messages",
    },
    {
        "name": "Sending messages using incoming webhooks",
        "uri": "slack://docs/messaging/sending-messages-using-incoming-webhooks",
        "url": "https://docs.slack.dev/messaging/sending-messages-using-incoming-webhooks",
    },
    {
        "name": "Sending and scheduling messages",
        "uri": "slack://docs/messaging/sending-and-scheduling-messages",
        "url": "https://docs.slack.dev/messaging/sending-and-scheduling-messages",
    },
    {
        "name": "Modifying messages",
        "uri": "slack://docs/messaging/modifying-messages",
        "url": "https://docs.slack.dev/messaging/modifying-messages",
    },
    {
        "name": "Formatting message text",
        "uri": "slack://docs/messaging/formatting-message-text",
        "url": "https://docs.slack.dev/messaging/formatting-message-text",
    },
    {
        "name": "Creating interactive messages",
        "uri": "slack://docs/messaging/creating-interactive-messages",
        "url": "https://docs.slack.dev/messaging/creating-interactive-messages",
    },
    {
        "name": "Working with and uploading files",
        "uri": "slack://docs/messaging/working-with-and-uploading-files",
        "url": "https://docs.slack.dev/messaging/working-with-files",
    },

    # App Manifests Documentation
    {
        "name": "Slack App Manifest",
        "uri": "slack://docs/manifest",
        "url": "https://docs.slack.dev/app-manifests",
    },
    {
        "name": "Creating and Configuring Apps with App Manifests",
        "uri": "slack://docs/manifest/configuring-apps",
        "url": "https://docs.slack.dev/app-manifests/configuring-apps-with-app-manifests",
    },

    # App Surfaces Documentation
    {
        "name": "App Surfaces Overview",
        "uri": "slack://docs/surfaces/overview",
        "url": "https://docs.slack.dev/surfaces",
    },
    {
        "name": "App Design",
        "uri": "slack://docs/surfaces/app-design",
        "url": "https://docs.slack.dev/surfaces/app-design",
    },
    {
        "name": "Modals",
        "uri": "slack://docs/surfaces/modals",
        "url": "https://docs.slack.dev/surfaces/modals",
    },
    {
        "name": "App Home",
        "uri": "slack://docs/surfaces/app-home",
        "url": "https://docs.slack.dev/surfaces/app-home",
    },
    {
        "name": "Canvas",
        "uri": "slack://docs/surfaces/canvases",
        "url": "https://docs.slack.dev/surfaces/canvases",
    },

    # Interactivity Documentation
    {
        "name": "Interactivity Overview",
        "uri": "slack://docs/interactivity/overview",
        "url": "https://docs.slack.dev/interactivity",
    },
    {
        "name": "Handling User Interaction",
        "uri": "slack://docs/interactivity/handling-user-interaction",
        "url": "https://docs.slack.dev/interactivity/handling-user-interaction",
    },
    {
        "name": "Implementing Shortcuts",
        "uri": "slack://docs/interactivity/implementing-shortcuts",
        "url": "https://docs.slack.dev/interactivity/implementing-shortcuts",
    },
    {
        "name": "Implementing Slash Commands",
        "uri": "slack://docs/interactivity/implementing-slash-commands",
        "url": "https://docs.slack.dev/interactivity/implementing-slash-commands",
    },
    {
        "name": "Adding Interactive Modals to Home Tab",
        "uri": "slack://docs/interactivity/adding-interactive-modals-to-home-tab",
        "url": "https://docs.slack.dev/interactivity/adding-interactive-modals-to-home-tab",
    },
    {
        "name": "Deep Linking",
        "uri": "slack://docs/interactivity/deep-linking",
        "url": "https://docs.slack.dev/interactivity/deep-linking",
    },

    # Block Kit Documentation
    {
        "name": "Block Kit",
        "uri": "slack://docs/block-kit",
        "url": "https://docs.slack.dev/block-kit",
    },
    {
        "name": "Designing with Block Kit",
        "uri": "slack://docs/block-kit/designing-with-block-kit",
        "url": "https://docs.slack.dev/block-kit/designing-with-block-kit",
    },
    {
        "name": "Formatting with Rich Text",
        "uri": "slack://docs/block-kit/formatting-with-rich-text",
        "url": "https://docs.slack.dev/block-kit/formatting-with-rich-text",
    },
    {
        "name": "Upgrading Outmoded Dialogs to Modals",
        "uri": "slack://docs/block-kit/upgrading-outmoded-dialogs-to-modals",
        "url": "https://docs.slack.dev/block-kit/upgrading-outmoded-dialogs-to-modals",
    },

    # Enterprise Grid Documentation
    {
        "name": "Enterprise Grid Overview",
        "uri": "slack://docs/enterprise-grid/overview",
        "url": "https://docs.slack.dev/enterprise-grid",
    },
    {
        "name": "Developing for Enterprise Grid",
        "uri": "slack://docs/enterprise-grid/developing",
        "url": "https://docs.slack.dev/enterprise-grid/developing-for-enterprise-grid",
    },
    {
        "name": "Testing Enterprise Grid Apps",
        "uri": "slack://docs/enterprise-grid/testing",
        "url": "https://docs.slack.dev/enterprise-grid/testing-enterprise-grid-apps",
    },
    {
        "name": "Migrating existing apps to Enterprise Grid",
        "uri": "slack://docs/enterprise-grid/org-ready-apps",
        "url": "https://docs.slack.dev/enterprise-grid/migrating-to-organization-wide-deployment",
    },
    {
        "name": "Managing organization-ready apps",
        "uri": "slack://docs/enterprise-grid/organization-settings",
        "url": "https://docs.slack.dev/enterprise-grid/organization-ready-apps",
    },

    # Other Documentation
    {
        "name": "Slack Authentication",
        "uri": "slack://docs/authentication",
        "url": "https://docs.slack.dev/authentication",
    },
    {
        "name": "Slack App Distribution",
        "uri": "slack://docs/distribution",
        "url": "https://docs.slack.dev/distribution",
    },
    {
        "name": "Slack Workflows",
        "uri": "slack://docs/workflows",
        "url": "https://docs.slack.dev/workflows",
    }
]

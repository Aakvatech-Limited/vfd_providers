from vfd_providers.patches.custom_fields import vfd_providers_updated_custom_fields


def execute():
    # Keep existing field definitions, including customizations made on the site.
    vfd_providers_updated_custom_fields.execute(update=False)

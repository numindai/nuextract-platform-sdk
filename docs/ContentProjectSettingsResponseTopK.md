# ContentProjectSettingsResponseTopK

Maximum number of candidate tokens, from 10 to 500 inclusive. Use 'disabled' to remove the limit.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------

## Example

```python
from numind.models.content_project_settings_response_top_k import (
    ContentProjectSettingsResponseTopK,
)

# TODO update the JSON string below
json = "{}"
# create an instance of ContentProjectSettingsResponseTopK from a JSON string
content_project_settings_response_top_k_instance = (
    ContentProjectSettingsResponseTopK.from_json(json)
)
# print the JSON string representation of the object
print(ContentProjectSettingsResponseTopK.to_json())

# convert the object into a dict
content_project_settings_response_top_k_dict = (
    content_project_settings_response_top_k_instance.to_dict()
)
# create an instance of ContentProjectSettingsResponseTopK from a dict
content_project_settings_response_top_k_from_dict = (
    ContentProjectSettingsResponseTopK.from_dict(
        content_project_settings_response_top_k_dict
    )
)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



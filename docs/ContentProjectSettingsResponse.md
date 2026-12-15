# ContentProjectSettingsResponse

Project settings.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**temperature** | **float** | Model temperature. Controls output diversity. Ranges between 0 and 2. | 
**top_p** | **float** | Cumulative probability threshold for token sampling, from 0.5 to 1 inclusive. | 
**top_k** | [**ContentProjectSettingsResponseTopK**](ContentProjectSettingsResponseTopK.md) |  | 
**rasterization_dpi** | [**ContentProjectSettingsResponseRasterizationDPI**](ContentProjectSettingsResponseRasterizationDPI.md) |  | 
**image_width** | [**ContentProjectSettingsResponseImageWidth**](ContentProjectSettingsResponseImageWidth.md) |  | 
**preferred_modality** | **str** | Preferred document modality: image, text, or image_and_text. Falls back to the available modalities when the preferred kind is absent. | 
**max_output_tokens** | **str** | Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled. | 
**enable_thinking** | **bool** | Enable thinking/reasoning. | 
**thinking_token_budget** | **str** | Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled. | 
**loop_detection** | **bool** | Stop the generation when the model repeats itself. | 
**random_seed** | **str** | Inference seed setting. Use a string containing a 64-bit integer for a fixed seed, or &#x60;random&#x60; to generate one for each inference. | 

## Example

```python
from numind.models.content_project_settings_response import (
    ContentProjectSettingsResponse,
)

# TODO update the JSON string below
json = "{}"
# create an instance of ContentProjectSettingsResponse from a JSON string
content_project_settings_response_instance = ContentProjectSettingsResponse.from_json(
    json
)
# print the JSON string representation of the object
print(ContentProjectSettingsResponse.to_json())

# convert the object into a dict
content_project_settings_response_dict = (
    content_project_settings_response_instance.to_dict()
)
# create an instance of ContentProjectSettingsResponse from a dict
content_project_settings_response_from_dict = ContentProjectSettingsResponse.from_dict(
    content_project_settings_response_dict
)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



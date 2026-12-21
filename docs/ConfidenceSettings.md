# ConfidenceSettings


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**preferred_modality** | **str** | Preferred document modality: image, text, or image_and_text. Falls back to the available modalities when the preferred kind is absent. | [optional] 
**confidence_recalibration_temperature** | **float** | Must be greater than 0 and at most 10. The default (1.0) leaves scores unchanged. Lower values move scores toward 0.5 and higher values push them toward 0 or 1. | [optional] 

## Example

```python
from numind.models.confidence_settings import ConfidenceSettings

# TODO update the JSON string below
json = "{}"
# create an instance of ConfidenceSettings from a JSON string
confidence_settings_instance = ConfidenceSettings.from_json(json)
# print the JSON string representation of the object
print(ConfidenceSettings.to_json())

# convert the object into a dict
confidence_settings_dict = confidence_settings_instance.to_dict()
# create an instance of ConfidenceSettings from a dict
confidence_settings_from_dict = ConfidenceSettings.from_dict(confidence_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



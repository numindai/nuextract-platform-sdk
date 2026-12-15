# ConfidenceParameters


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**template** | **object** |  | 
**extraction** | **object** |  | 
**instructions** | **str** |  | 
**examples** | [**List[ConfidenceExample]**](ConfidenceExample.md) |  | [optional] 
**settings** | [**ConfidenceSettings**](ConfidenceSettings.md) |  | [optional] 

## Example

```python
from numind.models.confidence_parameters import ConfidenceParameters

# TODO update the JSON string below
json = "{}"
# create an instance of ConfidenceParameters from a JSON string
confidence_parameters_instance = ConfidenceParameters.from_json(json)
# print the JSON string representation of the object
print(ConfidenceParameters.to_json())

# convert the object into a dict
confidence_parameters_dict = confidence_parameters_instance.to_dict()
# create an instance of ConfidenceParameters from a dict
confidence_parameters_from_dict = ConfidenceParameters.from_dict(
    confidence_parameters_dict
)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



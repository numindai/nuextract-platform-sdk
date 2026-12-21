# ConfidenceResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**scores** | **object** |  | 
**output_tokens** | **int** |  | 
**input_tokens** | **int** |  | 
**total_tokens** | **int** |  | 
**logprobs** | **float** | Sum of the original confidence marker log probabilities. | 
**output_prob** | **float** | Geometric mean of the recalibrated leaf scores, including list completeness scores. | 
**finish_reason** | **str** |  | 
**model** | **str** |  | 

## Example

```python
from numind.models.confidence_response import ConfidenceResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ConfidenceResponse from a JSON string
confidence_response_instance = ConfidenceResponse.from_json(json)
# print the JSON string representation of the object
print(ConfidenceResponse.to_json())

# convert the object into a dict
confidence_response_dict = confidence_response_instance.to_dict()
# create an instance of ConfidenceResponse from a dict
confidence_response_from_dict = ConfidenceResponse.from_dict(confidence_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



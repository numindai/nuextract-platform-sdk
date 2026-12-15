# numind.openapi_client.TemplateGenerationApi

All URIs are relative to *https://nuextract.ai*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_api_template_generation_jobs_templatejobid**](TemplateGenerationApi.md#get_api_template_generation_jobs_templatejobid) | **GET** /api/template-generation/jobs/{templateJobId} | 
[**post_api_template_generation_jobs**](TemplateGenerationApi.md#post_api_template_generation_jobs) | **POST** /api/template-generation/jobs | 
[**post_api_template_generation_jobs_text**](TemplateGenerationApi.md#post_api_template_generation_jobs_text) | **POST** /api/template-generation/jobs/text | 


# **get_api_template_generation_jobs_templatejobid**
> TemplateResponse get_api_template_generation_jobs_templatejobid(template_job_id, x_organization_id=x_organization_id)


 Get template generation result of a specific job by its unique identifier.

#### Response:
 Returns a JSON representing the derived template.
 In case the derivation fails, an empty template is returned.

#### Error Responses:
`404 Not Found` - If a template generation job with the specified ID does not exist.

`403 Forbidden` - If the user does not have permission to access this job.
   

### Example

* OAuth Authentication (oauth2Auth):

```python
import numind.openapi_client
from numind.models.template_response import TemplateResponse
from numind.openapi_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://nuextract.ai
# See configuration.py for a list of all supported configuration parameters.
configuration = numind.openapi_client.Configuration(host="https://nuextract.ai")

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with numind.openapi_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = numind.openapi_client.TemplateGenerationApi(api_client)
    template_job_id = "template_job_id_example"  # str | Unique template job identifier.
    x_organization_id = "x_organization_id_example"  # str | Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key. (optional)

    try:
        api_response = api_instance.get_api_template_generation_jobs_templatejobid(
            template_job_id, x_organization_id=x_organization_id
        )
        print(
            "The response of TemplateGenerationApi->get_api_template_generation_jobs_templatejobid:\n"
        )
        pprint(api_response)
    except Exception as e:
        print(
            "Exception when calling TemplateGenerationApi->get_api_template_generation_jobs_templatejobid: %s\n"
            % e
        )
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **template_job_id** | **str**| Unique template job identifier. | 
 **x_organization_id** | **str**| Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key. | [optional] 

### Return type

[**TemplateResponse**](TemplateResponse.md)

### Authorization

[oauth2Auth](../README.md#oauth2Auth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Job completed successfully. |  -  |
**206** | Job completed with a partial result. |  -  |
**0** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **post_api_template_generation_jobs**
> JobIdResponse post_api_template_generation_jobs(body, x_organization_id=x_organization_id, rasterization_dpi=rasterization_dpi, enable_thinking=enable_thinking, thinking_token_budget=thinking_token_budget, loop_detection=loop_detection, image_width=image_width, preferred_modality=preferred_modality, timeout=timeout, low_priority=low_priority)


 Derive a template from the provided **File** as an async job.
 Potentially, this endpoint can equally be used to correct the template to conform to the NuExtract standard.
 The **File** can be a text document, an image, or any document that can be converted to an image (e.g. PDF, Excel, etc.).
 The `rasterizationDPI` parameter controls the conversion resolution and defaults to `automatic` when omitted.
 The resulting template is a JSON object that can be used as a project template.

#### Response:
 Returns a JSON containing the job ID that can be used to retrieve the job status and results.

 If the job is completed successfully, the job's output data will contain the derived template.
 The response is an empty template if the derivation fails.

#### Error Responses:
`403 Forbidden` - If the user's billing quota is exceeded.
   
#### Settings:
Omitted settings use template-generation defaults: thinking disabled, thinking token budget 15000,
and loop detection enabled.


### Example

* OAuth Authentication (oauth2Auth):

```python
import numind.openapi_client
from numind.models.job_id_response import JobIdResponse
from numind.openapi_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://nuextract.ai
# See configuration.py for a list of all supported configuration parameters.
configuration = numind.openapi_client.Configuration(host="https://nuextract.ai")

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with numind.openapi_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = numind.openapi_client.TemplateGenerationApi(api_client)
    body = None  # bytes |
    x_organization_id = "x_organization_id_example"  # str | Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key. (optional)
    rasterization_dpi = "rasterization_dpi_example"  # str | Resolution used to convert formatted documents (PDFs, etc.) to images, in dots per inch. Use 'automatic' or an integer between 1 and 600. Numeric strings are also accepted. Ignored for files that are already images or text. (optional)
    enable_thinking = True  # bool | Enable thinking/reasoning. (optional)
    thinking_token_budget = "thinking_token_budget_example"  # str | Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled. (optional)
    loop_detection = (
        True  # bool | Stop the generation when the model repeats itself. (optional)
    )
    image_width = "image_width_example"  # str | Original standalone images only (not PDF/TIFF or converted pages). Use automatic for a 1920 px short side, original to preserve the upload, or a positive integer for the upright image width in pixels. Aspect ratio is preserved; upscaling is allowed. (optional)
    preferred_modality = "preferred_modality_example"  # str | Preferred document modality: image, text, or image_and_text. Falls back to the available modalities when the preferred kind is absent. (optional)
    timeout = "timeout_example"  # str | Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h (optional)
    low_priority = False  # bool | Submit this job with lower scheduling priority in the job queue and inference engine. (optional) (default to False)

    try:
        api_response = api_instance.post_api_template_generation_jobs(
            body,
            x_organization_id=x_organization_id,
            rasterization_dpi=rasterization_dpi,
            enable_thinking=enable_thinking,
            thinking_token_budget=thinking_token_budget,
            loop_detection=loop_detection,
            image_width=image_width,
            preferred_modality=preferred_modality,
            timeout=timeout,
            low_priority=low_priority,
        )
        print(
            "The response of TemplateGenerationApi->post_api_template_generation_jobs:\n"
        )
        pprint(api_response)
    except Exception as e:
        print(
            "Exception when calling TemplateGenerationApi->post_api_template_generation_jobs: %s\n"
            % e
        )
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **body** | **bytes**|  | 
 **x_organization_id** | **str**| Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key. | [optional] 
 **rasterization_dpi** | **str**| Resolution used to convert formatted documents (PDFs, etc.) to images, in dots per inch. Use &#39;automatic&#39; or an integer between 1 and 600. Numeric strings are also accepted. Ignored for files that are already images or text. | [optional] 
 **enable_thinking** | **bool**| Enable thinking/reasoning. | [optional] 
 **thinking_token_budget** | **str**| Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled. | [optional] 
 **loop_detection** | **bool**| Stop the generation when the model repeats itself. | [optional] 
 **image_width** | **str**| Original standalone images only (not PDF/TIFF or converted pages). Use automatic for a 1920 px short side, original to preserve the upload, or a positive integer for the upright image width in pixels. Aspect ratio is preserved; upscaling is allowed. | [optional] 
 **preferred_modality** | **str**| Preferred document modality: image, text, or image_and_text. Falls back to the available modalities when the preferred kind is absent. | [optional] 
 **timeout** | **str**| Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h | [optional] 
 **low_priority** | **bool**| Submit this job with lower scheduling priority in the job queue and inference engine. | [optional] [default to False]

### Return type

[**JobIdResponse**](JobIdResponse.md)

### Authorization

[oauth2Auth](../README.md#oauth2Auth)

### HTTP request headers

 - **Content-Type**: application/octet-stream
 - **Accept**: application/json, text/plain

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**400** | Invalid value for: query parameter enableThinking, Invalid value for: query parameter loopDetection, Invalid value for: body, Invalid value for: query parameter lowPriority |  -  |
**0** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **post_api_template_generation_jobs_text**
> JobIdResponse post_api_template_generation_jobs_text(template_request, x_organization_id=x_organization_id, enable_thinking=enable_thinking, thinking_token_budget=thinking_token_budget, loop_detection=loop_detection, image_width=image_width, preferred_modality=preferred_modality, timeout=timeout, low_priority=low_priority)


 Derive a template from the provided natural language description as an async job.
 Potentially, this endpoint can equally be used to correct the template to conform to the NuExtract standard.
 The resulting template is a JSON object that can be used as a project template.

#### Response:
 Returns a JSON containing the job ID that can be used to retrieve the job status and results.

 If the job is completed successfully, the job's output data will contain the derived template.
 The response is an empty template if the derivation fails.

#### Error Responses:
`403 Forbidden` - If the user's billing quota is exceeded.
   
#### Settings:
Omitted settings use template-generation defaults: thinking disabled, thinking token budget 15000,
and loop detection enabled.


### Example

* OAuth Authentication (oauth2Auth):

```python
import numind.openapi_client
from numind.models.job_id_response import JobIdResponse
from numind.models.template_request import TemplateRequest
from numind.openapi_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://nuextract.ai
# See configuration.py for a list of all supported configuration parameters.
configuration = numind.openapi_client.Configuration(host="https://nuextract.ai")

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with numind.openapi_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = numind.openapi_client.TemplateGenerationApi(api_client)
    template_request = {
        "description": "[EXAMPLE ONLY] Create a template that extracts key information from an order confirmation email. The template should be able to pull details like the order ID, customer ID, date and time of the order, status, total amount, currency, item details (product ID, quantity, and unit price), shipping address, any customer requests or delivery preferences, and the estimated delivery date."
    }  # TemplateRequest |
    x_organization_id = "x_organization_id_example"  # str | Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key. (optional)
    enable_thinking = True  # bool | Enable thinking/reasoning. (optional)
    thinking_token_budget = "thinking_token_budget_example"  # str | Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled. (optional)
    loop_detection = (
        True  # bool | Stop the generation when the model repeats itself. (optional)
    )
    image_width = "image_width_example"  # str | Original standalone images only (not PDF/TIFF or converted pages). Use automatic for a 1920 px short side, original to preserve the upload, or a positive integer for the upright image width in pixels. Aspect ratio is preserved; upscaling is allowed. (optional)
    preferred_modality = "preferred_modality_example"  # str | Preferred document modality: image, text, or image_and_text. Falls back to the available modalities when the preferred kind is absent. (optional)
    timeout = "timeout_example"  # str | Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h (optional)
    low_priority = False  # bool | Submit this job with lower scheduling priority in the job queue and inference engine. (optional) (default to False)

    try:
        api_response = api_instance.post_api_template_generation_jobs_text(
            template_request,
            x_organization_id=x_organization_id,
            enable_thinking=enable_thinking,
            thinking_token_budget=thinking_token_budget,
            loop_detection=loop_detection,
            image_width=image_width,
            preferred_modality=preferred_modality,
            timeout=timeout,
            low_priority=low_priority,
        )
        print(
            "The response of TemplateGenerationApi->post_api_template_generation_jobs_text:\n"
        )
        pprint(api_response)
    except Exception as e:
        print(
            "Exception when calling TemplateGenerationApi->post_api_template_generation_jobs_text: %s\n"
            % e
        )
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **template_request** | [**TemplateRequest**](TemplateRequest.md)|  | 
 **x_organization_id** | **str**| Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key. | [optional] 
 **enable_thinking** | **bool**| Enable thinking/reasoning. | [optional] 
 **thinking_token_budget** | **str**| Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled. | [optional] 
 **loop_detection** | **bool**| Stop the generation when the model repeats itself. | [optional] 
 **image_width** | **str**| Original standalone images only (not PDF/TIFF or converted pages). Use automatic for a 1920 px short side, original to preserve the upload, or a positive integer for the upright image width in pixels. Aspect ratio is preserved; upscaling is allowed. | [optional] 
 **preferred_modality** | **str**| Preferred document modality: image, text, or image_and_text. Falls back to the available modalities when the preferred kind is absent. | [optional] 
 **timeout** | **str**| Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h | [optional] 
 **low_priority** | **bool**| Submit this job with lower scheduling priority in the job queue and inference engine. | [optional] [default to False]

### Return type

[**JobIdResponse**](JobIdResponse.md)

### Authorization

[oauth2Auth](../README.md#oauth2Auth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, text/plain

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**400** | Invalid value for: query parameter enableThinking, Invalid value for: query parameter loopDetection, Invalid value for: body, Invalid value for: query parameter lowPriority |  -  |
**0** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


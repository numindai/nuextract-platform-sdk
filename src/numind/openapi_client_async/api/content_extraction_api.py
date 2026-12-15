"""
NuExtract Platform

 NB: you can also interact with this API via the [Python SDK](https://github.com/numindai/nuextract-platform-sdk).  ## Extracting Information from Documents  Once your structured extraction project is ready, submit a document to the endpoint:  `https://nuextract.ai/api/structured-extraction/{structuredProjectId}/jobs`  To use it, you need:  - To create an API key in the [Account section](https://nuextract.ai/app/user?content=api) - To replace `{structuredProjectId}` by the project ID found in the API tab of the structured extraction project  This endpoint creates an asynchronous extraction job. Use the returned `jobId` to retrieve the result from:  `https://nuextract.ai/api/structured-extraction/jobs/{structuredExtractionJobId}`  You can test your extraction endpoint in your terminal using this command-line example with curl (make sure that you replace values of `STRUCTURED_PROJECT_ID` and `NUEXTRACT_API_KEY`):  ```bash NUEXTRACT_API_KEY=\"_your_api_key_here_\"; \\ STRUCTURED_PROJECT_ID=\"a24fd84a-44ab-4fd4-95a9-bebd46e4768b\"; \\ JOB_ID=$(curl \"https://nuextract.ai/api/structured-extraction/${STRUCTURED_PROJECT_ID}/jobs\" \\   -X POST \\   -H \"Authorization: Bearer ${NUEXTRACT_API_KEY}\" \\   -F \"file=@${FILE_NAME}\" | jq -r '.jobId')  curl \"https://nuextract.ai/api/structured-extraction/jobs/${JOB_ID}\" \\   -H \"Authorization: Bearer ${NUEXTRACT_API_KEY}\" ```  You can also use the [Python SDK](https://github.com/numindai/nuextract-platform-sdk#documentation), by replacing the `project_id`, `api_key` and request values in the following code:  ```python import asyncio from numind import NuMindAsync  client = NuMindAsync(api_key=api_key) requests = [{}]  async def main():     return [         await client.extract_structured_data(project_id, **request_kwargs)         for request_kwargs in requests     ]  responses = asyncio.run(main()) ```  ## Using the Platform via API  Everything you can do on the web platform can be done via API -  check the [user guide](https://www.notion.so/User-Guide-17c16b1df8c580d3a579ebfb24ddbea7?pvs=21) to learn about how the platform works.  This can be useful to create projects automatically, or to make your production more robust for example.  ### Main resources  - **Structured Extraction Project** - user project for structured extraction, identified by `structuredProjectId` - **Content Extraction Project** - user project for content extraction, identified by `contentProjectId` - **File** - uploaded file,  identified by `fileId`, stored up to two weeks if not tied to an **Example** - **Document** - internal representation of a document, identified by `documentId`, created from a File, stored up to two weeks if not tied to an Example - **Example** - document-extraction pair given to teach NuExtract, identified by `structuredExampleId`, created from a Document - **Job** - asynchronous extraction task, identified by `structuredExtractionJobId`  ### Most common API operations  #### Structured extraction  - Creating a **Structured Extraction Project** via `POST /api/structured-extraction` - Changing the template of a **Structured Extraction Project** via `PATCH /api/structured-extraction/{structuredProjectId}` - Changing settings of a **Structured Extraction Project** via `PATCH /api/structured-extraction/{structuredProjectId}/settings` - Uploading a file to a **File** via `POST /api/files` (up to 2 weeks storage) - Starting a structured extraction **Job** via `POST /api/structured-extraction/{structuredProjectId}/jobs` - Reading a structured extraction **Job** result via `GET /api/structured-extraction/jobs/{structuredExtractionJobId}` - Starting a localization **Job** from a completed structured extraction via `POST /api/localization/jobs/from-extraction/{sourceJobId}` - Starting a localization **Job** from a document and extraction JSON via `POST /api/localization/jobs/document/{documentId}` - Starting a localization **Job** from an uploaded file and extraction JSON via multipart `POST /api/localization/jobs` - Reading localization via `GET /api/localization/jobs/{localizationJobId}` (check progress with `GET /api/jobs/{localizationJobId}/status`) - Starting a confidence scoring **Job** from a completed structured extraction via `POST /api/confidence-scoring/jobs/from-extraction/{sourceJobId}` - Starting a confidence scoring **Job** from a document, template and extraction JSON via `POST /api/confidence-scoring/jobs/document/{documentId}` - Starting a confidence scoring **Job** from an uploaded file, template and extraction JSON via multipart `POST /api/confidence-scoring/jobs` - Reading confidence scores via `GET /api/confidence-scoring/jobs/{confidenceJobId}` (check progress with `GET /api/jobs/{confidenceJobId}/status`) - Adding an **Example** to a **Structured Extraction Project** via `POST /api/structured-extraction/{structuredProjectId}/examples`  #### Content extraction  - Creating a **Content Extraction Project** via `POST /api/content-extraction` - Changing settings of a **Content Extraction Project** via `PATCH /api/content-extraction/{contentProjectId}/settings` - Uploading a file to a **File** via `POST /api/files` (up to 2 weeks storage) - Starting a content extraction **Job** via `POST /api/content-extraction/jobs` - Reading a content extraction **Job** result via `GET /api/content-extraction/jobs/{contentExtractionJobId}`  ## Testing with a temporary authorization  This documentation allows you to directly test the API. From the [platform API reference](https://nuextract.ai/doc), requests use your session automatically. Otherwise, click on \"Authorize\", then on \"Authorize\" under `oauth2Auth`, and sign in. You can then open an API endpoint, e.g. `POST /api/structured-extraction/{structuredProjectId}/jobs`, press “Try it out”, fill out the body, and press “Execute” to start a job.

The version of the OpenAPI document:
Generated by OpenAPI Generator (https://openapi-generator.tech)

Do not edit the class manually.
"""  # noqa: E501

from typing import Annotated, Any, Dict, List, Optional, Tuple, Union

from pydantic import (
    Field,
    StrictBool,
    StrictBytes,
    StrictFloat,
    StrictInt,
    StrictStr,
    validate_call,
)

from numind.api_response import ApiResponse
from numind.models.content_extraction_response import ContentExtractionResponse
from numind.models.job_id_response import JobIdResponse
from numind.openapi_client_async.api_client import ApiClient, RequestSerialized
from numind.openapi_client_async.rest import RESTResponseType


class ContentExtractionApi:
    """
    NOTE: This class is auto generated by OpenAPI Generator
    Ref: https://openapi-generator.tech

    Do not edit the class manually.
    """

    def __init__(self, api_client=None) -> None:
        if api_client is None:
            api_client = ApiClient.get_default()
        self.api_client = api_client

    @validate_call
    async def get_api_content_extraction_jobs_contentextractionjobid(
        self,
        content_extraction_job_id: Annotated[
            StrictStr, Field(description="Unique content extraction job identifier.")
        ],
        x_organization_id: Annotated[
            Optional[StrictStr],
            Field(
                description="Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key."
            ),
        ] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)], Annotated[StrictFloat, Field(gt=0)]
            ],
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ContentExtractionResponse:
        """
        get_api_content_extraction_jobs_contentextractionjobid

          Get content extraction result of a specific job by its unique identifier.  #### Response:  Returns a markdown string representing the extracted content.  `isTruncated` is true when at least one document part stops at a token limit; the combined result may be incomplete.  #### Error Responses: `404 Not Found` - If a content extraction job with the specified ID does not exist.  `403 Forbidden` - If the user does not have permission to access this job.

        :param content_extraction_job_id: Unique content extraction job identifier. (required)
        :type content_extraction_job_id: str
        :param x_organization_id: Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key.
        :type x_organization_id: str
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """  # noqa: E501
        _param = self._get_api_content_extraction_jobs_contentextractionjobid_serialize(
            content_extraction_job_id=content_extraction_job_id,
            x_organization_id=x_organization_id,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            "200": "ContentExtractionResponse",
            "default": "Error",
        }
        response_data = await self.api_client.call_api(
            *_param, _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        ).data

    @validate_call
    async def get_api_content_extraction_jobs_contentextractionjobid_with_http_info(
        self,
        content_extraction_job_id: Annotated[
            StrictStr, Field(description="Unique content extraction job identifier.")
        ],
        x_organization_id: Annotated[
            Optional[StrictStr],
            Field(
                description="Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key."
            ),
        ] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)], Annotated[StrictFloat, Field(gt=0)]
            ],
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[ContentExtractionResponse]:
        """
        get_api_content_extraction_jobs_contentextractionjobid

          Get content extraction result of a specific job by its unique identifier.  #### Response:  Returns a markdown string representing the extracted content.  `isTruncated` is true when at least one document part stops at a token limit; the combined result may be incomplete.  #### Error Responses: `404 Not Found` - If a content extraction job with the specified ID does not exist.  `403 Forbidden` - If the user does not have permission to access this job.

        :param content_extraction_job_id: Unique content extraction job identifier. (required)
        :type content_extraction_job_id: str
        :param x_organization_id: Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key.
        :type x_organization_id: str
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """  # noqa: E501
        _param = self._get_api_content_extraction_jobs_contentextractionjobid_serialize(
            content_extraction_job_id=content_extraction_job_id,
            x_organization_id=x_organization_id,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            "200": "ContentExtractionResponse",
            "default": "Error",
        }
        response_data = await self.api_client.call_api(
            *_param, _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        )

    @validate_call
    async def get_api_content_extraction_jobs_contentextractionjobid_without_preload_content(
        self,
        content_extraction_job_id: Annotated[
            StrictStr, Field(description="Unique content extraction job identifier.")
        ],
        x_organization_id: Annotated[
            Optional[StrictStr],
            Field(
                description="Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key."
            ),
        ] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)], Annotated[StrictFloat, Field(gt=0)]
            ],
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """
        get_api_content_extraction_jobs_contentextractionjobid

          Get content extraction result of a specific job by its unique identifier.  #### Response:  Returns a markdown string representing the extracted content.  `isTruncated` is true when at least one document part stops at a token limit; the combined result may be incomplete.  #### Error Responses: `404 Not Found` - If a content extraction job with the specified ID does not exist.  `403 Forbidden` - If the user does not have permission to access this job.

        :param content_extraction_job_id: Unique content extraction job identifier. (required)
        :type content_extraction_job_id: str
        :param x_organization_id: Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key.
        :type x_organization_id: str
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """  # noqa: E501
        _param = self._get_api_content_extraction_jobs_contentextractionjobid_serialize(
            content_extraction_job_id=content_extraction_job_id,
            x_organization_id=x_organization_id,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            "200": "ContentExtractionResponse",
            "default": "Error",
        }
        response_data = await self.api_client.call_api(
            *_param, _request_timeout=_request_timeout
        )
        return response_data.response

    def _get_api_content_extraction_jobs_contentextractionjobid_serialize(
        self,
        content_extraction_job_id,
        x_organization_id,
        _request_auth,
        _content_type,
        _headers,
        _host_index,
    ) -> RequestSerialized:

        _host = None

        _collection_formats: Dict[str, str] = {}

        _path_params: Dict[str, str] = {}
        _query_params: List[Tuple[str, str]] = []
        _header_params: Dict[str, Any] = self.api_client._merge_headers(_headers)
        _form_params: List[Tuple[str, str]] = []
        _files: Dict[
            str, Union[str, bytes, List[str], List[bytes], List[Tuple[str, bytes]]]
        ] = {}
        _body_params: Optional[bytes] = None

        # process the path parameters
        if content_extraction_job_id is not None:
            _path_params["contentExtractionJobId"] = content_extraction_job_id
        # process the query parameters
        # process the header parameters
        if x_organization_id is not None:
            self.api_client._set_header(
                _header_params, "x-organization-id", x_organization_id
            )
        # process the form parameters
        # process the body parameter

        # set the HTTP header `Accept`
        if not any(key.lower() == "accept" for key in _header_params):
            _header_params["Accept"] = self.api_client.select_header_accept(
                ["application/json"]
            )

        # authentication setting
        _auth_settings: List[str] = ["oauth2Auth"]

        return self.api_client.param_serialize(
            method="GET",
            resource_path="/api/content-extraction/jobs/{contentExtractionJobId}",
            path_params=_path_params,
            query_params=_query_params,
            header_params=_header_params,
            body=_body_params,
            post_params=_form_params,
            files=_files,
            auth_settings=_auth_settings,
            collection_formats=_collection_formats,
            _host=_host,
            _request_auth=_request_auth,
        )

    @validate_call
    async def post_api_content_extraction_jobs(
        self,
        file: Union[StrictBytes, StrictStr, Tuple[StrictStr, StrictBytes]],
        x_organization_id: Annotated[
            Optional[StrictStr],
            Field(
                description="Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key."
            ),
        ] = None,
        project_id: Annotated[
            Optional[StrictStr],
            Field(
                description="Optional content project identifier. When provided, project settings are used as fallback for inference parameters; this identifier is also attached to usage and billing events."
            ),
        ] = None,
        temperature: Annotated[
            Optional[
                Union[
                    Annotated[float, Field(le=2.0, strict=True, ge=0.0)],
                    Annotated[int, Field(le=2, strict=True, ge=0)],
                ]
            ],
            Field(
                description="Model temperature. Controls output diversity. Ranges between 0 and 2."
            ),
        ] = None,
        top_p: Annotated[
            Optional[
                Union[
                    Annotated[float, Field(le=1.0, strict=True, ge=0.5)],
                    Annotated[int, Field(le=1, strict=True, ge=1)],
                ]
            ],
            Field(
                description="Cumulative probability threshold for token sampling, from 0.5 to 1 inclusive."
            ),
        ] = None,
        top_k: Annotated[
            Optional[StrictStr],
            Field(
                description="Maximum number of candidate tokens, from 10 to 500 inclusive. Use 'disabled' to remove the limit."
            ),
        ] = None,
        rasterization_dpi: Annotated[
            Optional[StrictStr],
            Field(
                description="Resolution used to convert formatted documents (PDFs, etc.) to images, in dots per inch. Use 'automatic' or an integer between 1 and 600. Numeric strings are also accepted. Ignored for files that are already images or text."
            ),
        ] = None,
        image_width: Annotated[
            Optional[StrictStr],
            Field(
                description="Original standalone images only (not PDF/TIFF or converted pages). Use automatic for a 1920 px short side, original to preserve the upload, or a positive integer for the upright image width in pixels. Aspect ratio is preserved; upscaling is allowed."
            ),
        ] = None,
        preferred_modality: Annotated[
            Optional[StrictStr],
            Field(
                description="Preferred document modality: image, text, or image_and_text. Falls back to the available modalities when the preferred kind is absent."
            ),
        ] = None,
        max_output_tokens: Annotated[
            Optional[StrictStr],
            Field(
                description="Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled."
            ),
        ] = None,
        enable_thinking: Annotated[
            Optional[StrictBool], Field(description="Enable thinking/reasoning.")
        ] = None,
        thinking_token_budget: Annotated[
            Optional[StrictStr],
            Field(
                description="Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled."
            ),
        ] = None,
        loop_detection: Annotated[
            Optional[StrictBool],
            Field(description="Stop the generation when the model repeats itself."),
        ] = None,
        random_seed: Annotated[
            Optional[StrictStr],
            Field(
                description="Inference seed setting. Use a string containing a 64-bit integer for a fixed seed, or `random` to generate one for each inference."
            ),
        ] = None,
        timeout: Annotated[
            Optional[StrictStr],
            Field(
                description="Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h"
            ),
        ] = None,
        low_priority: Annotated[
            Optional[StrictBool],
            Field(
                description="Submit this job with lower scheduling priority in the job queue and inference engine."
            ),
        ] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)], Annotated[StrictFloat, Field(gt=0)]
            ],
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> JobIdResponse:
        """
        post_api_content_extraction_jobs

          Extract content from the provided file in markdown format as an async job.  The response contains extracted markdown together with the reasoning trace.  The model only accepts images. Therefore, some files are converted to images -  the **rasterizationDPI** parameter controls their resolution.   #### Response:  Returns a JSON containing the job ID that can be used to retrieve the job status and results.   If the job is completed successfully, the job's output data will contain a JSON representing the inference result.  The ***result*** field contains the extracted markdown. The ***thinking*** field contains the reasoning trace.  If one of the fields ***result*** or ***thinking*** is empty, the ***rawResponse*** field contains the raw model output.  and an HTTP code 206 is returned.      #### Settings: Request settings override the project settings when `projectId` is provided; otherwise omitted settings use platform defaults. Platform defaults: temperature 0.8, Top P 0.95, Top K 20, rasterization DPI `automatic`, output token budget 20000, thinking enabled, thinking token budget 15000, loop detection enabled, and random seed `2022`.

        :param file: (required)
        :type file: bytes
        :param x_organization_id: Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key.
        :type x_organization_id: str
        :param project_id: Optional content project identifier. When provided, project settings are used as fallback for inference parameters; this identifier is also attached to usage and billing events.
        :type project_id: str
        :param temperature: Model temperature. Controls output diversity. Ranges between 0 and 2.
        :type temperature: float
        :param top_p: Cumulative probability threshold for token sampling, from 0.5 to 1 inclusive.
        :type top_p: float
        :param top_k: Maximum number of candidate tokens, from 10 to 500 inclusive. Use 'disabled' to remove the limit.
        :type top_k: str
        :param rasterization_dpi: Resolution used to convert formatted documents (PDFs, etc.) to images, in dots per inch. Use 'automatic' or an integer between 1 and 600. Numeric strings are also accepted. Ignored for files that are already images or text.
        :type rasterization_dpi: str
        :param image_width: Original standalone images only (not PDF/TIFF or converted pages). Use automatic for a 1920 px short side, original to preserve the upload, or a positive integer for the upright image width in pixels. Aspect ratio is preserved; upscaling is allowed.
        :type image_width: str
        :param preferred_modality: Preferred document modality: image, text, or image_and_text. Falls back to the available modalities when the preferred kind is absent.
        :type preferred_modality: str
        :param max_output_tokens: Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled.
        :type max_output_tokens: str
        :param enable_thinking: Enable thinking/reasoning.
        :type enable_thinking: bool
        :param thinking_token_budget: Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled.
        :type thinking_token_budget: str
        :param loop_detection: Stop the generation when the model repeats itself.
        :type loop_detection: bool
        :param random_seed: Inference seed setting. Use a string containing a 64-bit integer for a fixed seed, or `random` to generate one for each inference.
        :type random_seed: str
        :param timeout: Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h
        :type timeout: str
        :param low_priority: Submit this job with lower scheduling priority in the job queue and inference engine.
        :type low_priority: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """  # noqa: E501
        _param = self._post_api_content_extraction_jobs_serialize(
            file=file,
            x_organization_id=x_organization_id,
            project_id=project_id,
            temperature=temperature,
            top_p=top_p,
            top_k=top_k,
            rasterization_dpi=rasterization_dpi,
            image_width=image_width,
            preferred_modality=preferred_modality,
            max_output_tokens=max_output_tokens,
            enable_thinking=enable_thinking,
            thinking_token_budget=thinking_token_budget,
            loop_detection=loop_detection,
            random_seed=random_seed,
            timeout=timeout,
            low_priority=low_priority,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            "200": "JobIdResponse",
            "400": "str",
            "default": "Error",
        }
        response_data = await self.api_client.call_api(
            *_param, _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        ).data

    @validate_call
    async def post_api_content_extraction_jobs_with_http_info(
        self,
        file: Union[StrictBytes, StrictStr, Tuple[StrictStr, StrictBytes]],
        x_organization_id: Annotated[
            Optional[StrictStr],
            Field(
                description="Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key."
            ),
        ] = None,
        project_id: Annotated[
            Optional[StrictStr],
            Field(
                description="Optional content project identifier. When provided, project settings are used as fallback for inference parameters; this identifier is also attached to usage and billing events."
            ),
        ] = None,
        temperature: Annotated[
            Optional[
                Union[
                    Annotated[float, Field(le=2.0, strict=True, ge=0.0)],
                    Annotated[int, Field(le=2, strict=True, ge=0)],
                ]
            ],
            Field(
                description="Model temperature. Controls output diversity. Ranges between 0 and 2."
            ),
        ] = None,
        top_p: Annotated[
            Optional[
                Union[
                    Annotated[float, Field(le=1.0, strict=True, ge=0.5)],
                    Annotated[int, Field(le=1, strict=True, ge=1)],
                ]
            ],
            Field(
                description="Cumulative probability threshold for token sampling, from 0.5 to 1 inclusive."
            ),
        ] = None,
        top_k: Annotated[
            Optional[StrictStr],
            Field(
                description="Maximum number of candidate tokens, from 10 to 500 inclusive. Use 'disabled' to remove the limit."
            ),
        ] = None,
        rasterization_dpi: Annotated[
            Optional[StrictStr],
            Field(
                description="Resolution used to convert formatted documents (PDFs, etc.) to images, in dots per inch. Use 'automatic' or an integer between 1 and 600. Numeric strings are also accepted. Ignored for files that are already images or text."
            ),
        ] = None,
        image_width: Annotated[
            Optional[StrictStr],
            Field(
                description="Original standalone images only (not PDF/TIFF or converted pages). Use automatic for a 1920 px short side, original to preserve the upload, or a positive integer for the upright image width in pixels. Aspect ratio is preserved; upscaling is allowed."
            ),
        ] = None,
        preferred_modality: Annotated[
            Optional[StrictStr],
            Field(
                description="Preferred document modality: image, text, or image_and_text. Falls back to the available modalities when the preferred kind is absent."
            ),
        ] = None,
        max_output_tokens: Annotated[
            Optional[StrictStr],
            Field(
                description="Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled."
            ),
        ] = None,
        enable_thinking: Annotated[
            Optional[StrictBool], Field(description="Enable thinking/reasoning.")
        ] = None,
        thinking_token_budget: Annotated[
            Optional[StrictStr],
            Field(
                description="Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled."
            ),
        ] = None,
        loop_detection: Annotated[
            Optional[StrictBool],
            Field(description="Stop the generation when the model repeats itself."),
        ] = None,
        random_seed: Annotated[
            Optional[StrictStr],
            Field(
                description="Inference seed setting. Use a string containing a 64-bit integer for a fixed seed, or `random` to generate one for each inference."
            ),
        ] = None,
        timeout: Annotated[
            Optional[StrictStr],
            Field(
                description="Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h"
            ),
        ] = None,
        low_priority: Annotated[
            Optional[StrictBool],
            Field(
                description="Submit this job with lower scheduling priority in the job queue and inference engine."
            ),
        ] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)], Annotated[StrictFloat, Field(gt=0)]
            ],
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[JobIdResponse]:
        """
        post_api_content_extraction_jobs

          Extract content from the provided file in markdown format as an async job.  The response contains extracted markdown together with the reasoning trace.  The model only accepts images. Therefore, some files are converted to images -  the **rasterizationDPI** parameter controls their resolution.   #### Response:  Returns a JSON containing the job ID that can be used to retrieve the job status and results.   If the job is completed successfully, the job's output data will contain a JSON representing the inference result.  The ***result*** field contains the extracted markdown. The ***thinking*** field contains the reasoning trace.  If one of the fields ***result*** or ***thinking*** is empty, the ***rawResponse*** field contains the raw model output.  and an HTTP code 206 is returned.      #### Settings: Request settings override the project settings when `projectId` is provided; otherwise omitted settings use platform defaults. Platform defaults: temperature 0.8, Top P 0.95, Top K 20, rasterization DPI `automatic`, output token budget 20000, thinking enabled, thinking token budget 15000, loop detection enabled, and random seed `2022`.

        :param file: (required)
        :type file: bytes
        :param x_organization_id: Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key.
        :type x_organization_id: str
        :param project_id: Optional content project identifier. When provided, project settings are used as fallback for inference parameters; this identifier is also attached to usage and billing events.
        :type project_id: str
        :param temperature: Model temperature. Controls output diversity. Ranges between 0 and 2.
        :type temperature: float
        :param top_p: Cumulative probability threshold for token sampling, from 0.5 to 1 inclusive.
        :type top_p: float
        :param top_k: Maximum number of candidate tokens, from 10 to 500 inclusive. Use 'disabled' to remove the limit.
        :type top_k: str
        :param rasterization_dpi: Resolution used to convert formatted documents (PDFs, etc.) to images, in dots per inch. Use 'automatic' or an integer between 1 and 600. Numeric strings are also accepted. Ignored for files that are already images or text.
        :type rasterization_dpi: str
        :param image_width: Original standalone images only (not PDF/TIFF or converted pages). Use automatic for a 1920 px short side, original to preserve the upload, or a positive integer for the upright image width in pixels. Aspect ratio is preserved; upscaling is allowed.
        :type image_width: str
        :param preferred_modality: Preferred document modality: image, text, or image_and_text. Falls back to the available modalities when the preferred kind is absent.
        :type preferred_modality: str
        :param max_output_tokens: Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled.
        :type max_output_tokens: str
        :param enable_thinking: Enable thinking/reasoning.
        :type enable_thinking: bool
        :param thinking_token_budget: Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled.
        :type thinking_token_budget: str
        :param loop_detection: Stop the generation when the model repeats itself.
        :type loop_detection: bool
        :param random_seed: Inference seed setting. Use a string containing a 64-bit integer for a fixed seed, or `random` to generate one for each inference.
        :type random_seed: str
        :param timeout: Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h
        :type timeout: str
        :param low_priority: Submit this job with lower scheduling priority in the job queue and inference engine.
        :type low_priority: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """  # noqa: E501
        _param = self._post_api_content_extraction_jobs_serialize(
            file=file,
            x_organization_id=x_organization_id,
            project_id=project_id,
            temperature=temperature,
            top_p=top_p,
            top_k=top_k,
            rasterization_dpi=rasterization_dpi,
            image_width=image_width,
            preferred_modality=preferred_modality,
            max_output_tokens=max_output_tokens,
            enable_thinking=enable_thinking,
            thinking_token_budget=thinking_token_budget,
            loop_detection=loop_detection,
            random_seed=random_seed,
            timeout=timeout,
            low_priority=low_priority,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            "200": "JobIdResponse",
            "400": "str",
            "default": "Error",
        }
        response_data = await self.api_client.call_api(
            *_param, _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        )

    @validate_call
    async def post_api_content_extraction_jobs_without_preload_content(
        self,
        file: Union[StrictBytes, StrictStr, Tuple[StrictStr, StrictBytes]],
        x_organization_id: Annotated[
            Optional[StrictStr],
            Field(
                description="Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key."
            ),
        ] = None,
        project_id: Annotated[
            Optional[StrictStr],
            Field(
                description="Optional content project identifier. When provided, project settings are used as fallback for inference parameters; this identifier is also attached to usage and billing events."
            ),
        ] = None,
        temperature: Annotated[
            Optional[
                Union[
                    Annotated[float, Field(le=2.0, strict=True, ge=0.0)],
                    Annotated[int, Field(le=2, strict=True, ge=0)],
                ]
            ],
            Field(
                description="Model temperature. Controls output diversity. Ranges between 0 and 2."
            ),
        ] = None,
        top_p: Annotated[
            Optional[
                Union[
                    Annotated[float, Field(le=1.0, strict=True, ge=0.5)],
                    Annotated[int, Field(le=1, strict=True, ge=1)],
                ]
            ],
            Field(
                description="Cumulative probability threshold for token sampling, from 0.5 to 1 inclusive."
            ),
        ] = None,
        top_k: Annotated[
            Optional[StrictStr],
            Field(
                description="Maximum number of candidate tokens, from 10 to 500 inclusive. Use 'disabled' to remove the limit."
            ),
        ] = None,
        rasterization_dpi: Annotated[
            Optional[StrictStr],
            Field(
                description="Resolution used to convert formatted documents (PDFs, etc.) to images, in dots per inch. Use 'automatic' or an integer between 1 and 600. Numeric strings are also accepted. Ignored for files that are already images or text."
            ),
        ] = None,
        image_width: Annotated[
            Optional[StrictStr],
            Field(
                description="Original standalone images only (not PDF/TIFF or converted pages). Use automatic for a 1920 px short side, original to preserve the upload, or a positive integer for the upright image width in pixels. Aspect ratio is preserved; upscaling is allowed."
            ),
        ] = None,
        preferred_modality: Annotated[
            Optional[StrictStr],
            Field(
                description="Preferred document modality: image, text, or image_and_text. Falls back to the available modalities when the preferred kind is absent."
            ),
        ] = None,
        max_output_tokens: Annotated[
            Optional[StrictStr],
            Field(
                description="Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled."
            ),
        ] = None,
        enable_thinking: Annotated[
            Optional[StrictBool], Field(description="Enable thinking/reasoning.")
        ] = None,
        thinking_token_budget: Annotated[
            Optional[StrictStr],
            Field(
                description="Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled."
            ),
        ] = None,
        loop_detection: Annotated[
            Optional[StrictBool],
            Field(description="Stop the generation when the model repeats itself."),
        ] = None,
        random_seed: Annotated[
            Optional[StrictStr],
            Field(
                description="Inference seed setting. Use a string containing a 64-bit integer for a fixed seed, or `random` to generate one for each inference."
            ),
        ] = None,
        timeout: Annotated[
            Optional[StrictStr],
            Field(
                description="Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h"
            ),
        ] = None,
        low_priority: Annotated[
            Optional[StrictBool],
            Field(
                description="Submit this job with lower scheduling priority in the job queue and inference engine."
            ),
        ] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)], Annotated[StrictFloat, Field(gt=0)]
            ],
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """
        post_api_content_extraction_jobs

          Extract content from the provided file in markdown format as an async job.  The response contains extracted markdown together with the reasoning trace.  The model only accepts images. Therefore, some files are converted to images -  the **rasterizationDPI** parameter controls their resolution.   #### Response:  Returns a JSON containing the job ID that can be used to retrieve the job status and results.   If the job is completed successfully, the job's output data will contain a JSON representing the inference result.  The ***result*** field contains the extracted markdown. The ***thinking*** field contains the reasoning trace.  If one of the fields ***result*** or ***thinking*** is empty, the ***rawResponse*** field contains the raw model output.  and an HTTP code 206 is returned.      #### Settings: Request settings override the project settings when `projectId` is provided; otherwise omitted settings use platform defaults. Platform defaults: temperature 0.8, Top P 0.95, Top K 20, rasterization DPI `automatic`, output token budget 20000, thinking enabled, thinking token budget 15000, loop detection enabled, and random seed `2022`.

        :param file: (required)
        :type file: bytes
        :param x_organization_id: Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key.
        :type x_organization_id: str
        :param project_id: Optional content project identifier. When provided, project settings are used as fallback for inference parameters; this identifier is also attached to usage and billing events.
        :type project_id: str
        :param temperature: Model temperature. Controls output diversity. Ranges between 0 and 2.
        :type temperature: float
        :param top_p: Cumulative probability threshold for token sampling, from 0.5 to 1 inclusive.
        :type top_p: float
        :param top_k: Maximum number of candidate tokens, from 10 to 500 inclusive. Use 'disabled' to remove the limit.
        :type top_k: str
        :param rasterization_dpi: Resolution used to convert formatted documents (PDFs, etc.) to images, in dots per inch. Use 'automatic' or an integer between 1 and 600. Numeric strings are also accepted. Ignored for files that are already images or text.
        :type rasterization_dpi: str
        :param image_width: Original standalone images only (not PDF/TIFF or converted pages). Use automatic for a 1920 px short side, original to preserve the upload, or a positive integer for the upright image width in pixels. Aspect ratio is preserved; upscaling is allowed.
        :type image_width: str
        :param preferred_modality: Preferred document modality: image, text, or image_and_text. Falls back to the available modalities when the preferred kind is absent.
        :type preferred_modality: str
        :param max_output_tokens: Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled.
        :type max_output_tokens: str
        :param enable_thinking: Enable thinking/reasoning.
        :type enable_thinking: bool
        :param thinking_token_budget: Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled.
        :type thinking_token_budget: str
        :param loop_detection: Stop the generation when the model repeats itself.
        :type loop_detection: bool
        :param random_seed: Inference seed setting. Use a string containing a 64-bit integer for a fixed seed, or `random` to generate one for each inference.
        :type random_seed: str
        :param timeout: Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h
        :type timeout: str
        :param low_priority: Submit this job with lower scheduling priority in the job queue and inference engine.
        :type low_priority: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """  # noqa: E501
        _param = self._post_api_content_extraction_jobs_serialize(
            file=file,
            x_organization_id=x_organization_id,
            project_id=project_id,
            temperature=temperature,
            top_p=top_p,
            top_k=top_k,
            rasterization_dpi=rasterization_dpi,
            image_width=image_width,
            preferred_modality=preferred_modality,
            max_output_tokens=max_output_tokens,
            enable_thinking=enable_thinking,
            thinking_token_budget=thinking_token_budget,
            loop_detection=loop_detection,
            random_seed=random_seed,
            timeout=timeout,
            low_priority=low_priority,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            "200": "JobIdResponse",
            "400": "str",
            "default": "Error",
        }
        response_data = await self.api_client.call_api(
            *_param, _request_timeout=_request_timeout
        )
        return response_data.response

    def _post_api_content_extraction_jobs_serialize(
        self,
        file,
        x_organization_id,
        project_id,
        temperature,
        top_p,
        top_k,
        rasterization_dpi,
        image_width,
        preferred_modality,
        max_output_tokens,
        enable_thinking,
        thinking_token_budget,
        loop_detection,
        random_seed,
        timeout,
        low_priority,
        _request_auth,
        _content_type,
        _headers,
        _host_index,
    ) -> RequestSerialized:

        _host = None

        _collection_formats: Dict[str, str] = {}

        _path_params: Dict[str, str] = {}
        _query_params: List[Tuple[str, str]] = []
        _header_params: Dict[str, Any] = self.api_client._merge_headers(_headers)
        _form_params: List[Tuple[str, str]] = []
        _files: Dict[
            str, Union[str, bytes, List[str], List[bytes], List[Tuple[str, bytes]]]
        ] = {}
        _body_params: Optional[bytes] = None

        # process the path parameters
        # process the query parameters
        if project_id is not None:
            _query_params.append(("projectId", project_id))

        if temperature is not None:
            _query_params.append(("temperature", temperature))

        if top_p is not None:
            _query_params.append(("topP", top_p))

        if top_k is not None:
            _query_params.append(("topK", top_k))

        if rasterization_dpi is not None:
            _query_params.append(("rasterizationDPI", rasterization_dpi))

        if image_width is not None:
            _query_params.append(("imageWidth", image_width))

        if preferred_modality is not None:
            _query_params.append(("preferredModality", preferred_modality))

        if max_output_tokens is not None:
            _query_params.append(("maxOutputTokens", max_output_tokens))

        if enable_thinking is not None:
            _query_params.append(("enableThinking", enable_thinking))

        if thinking_token_budget is not None:
            _query_params.append(("thinkingTokenBudget", thinking_token_budget))

        if loop_detection is not None:
            _query_params.append(("loopDetection", loop_detection))

        if random_seed is not None:
            _query_params.append(("randomSeed", random_seed))

        if timeout is not None:
            _query_params.append(("timeout", timeout))

        if low_priority is not None:
            _query_params.append(("lowPriority", low_priority))

        # process the header parameters
        if x_organization_id is not None:
            self.api_client._set_header(
                _header_params, "x-organization-id", x_organization_id
            )
        # process the form parameters
        if file is not None:
            _files["file"] = file
        # process the body parameter

        # set the HTTP header `Accept`
        if not any(key.lower() == "accept" for key in _header_params):
            _header_params["Accept"] = self.api_client.select_header_accept(
                ["application/json", "text/plain"]
            )

        # set the HTTP header `Content-Type`
        if _content_type:
            self.api_client._set_header(_header_params, "Content-Type", _content_type)
        else:
            _default_content_type = self.api_client.select_header_content_type(
                ["multipart/form-data"]
            )
            if _default_content_type is not None:
                self.api_client._set_header(
                    _header_params, "Content-Type", _default_content_type
                )

        # authentication setting
        _auth_settings: List[str] = ["oauth2Auth"]

        return self.api_client.param_serialize(
            method="POST",
            resource_path="/api/content-extraction/jobs",
            path_params=_path_params,
            query_params=_query_params,
            header_params=_header_params,
            body=_body_params,
            post_params=_form_params,
            files=_files,
            auth_settings=_auth_settings,
            collection_formats=_collection_formats,
            _host=_host,
            _request_auth=_request_auth,
        )

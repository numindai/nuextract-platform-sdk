"""
NuExtract Platform

 NB: you can also interact with this API via the [Python SDK](https://github.com/numindai/nuextract-platform-sdk).  ## Extracting Information from Documents  Once your structured extraction project is ready, submit a document to the endpoint:  `https://nuextract.ai/api/structured-extraction/{structuredProjectId}/jobs`  To use it, you need:  - To create an API key in the [Account section](https://nuextract.ai/app/user?content=api) - To replace `{structuredProjectId}` by the project ID found in the API tab of the structured extraction project  This endpoint creates an asynchronous extraction job. Use the returned `jobId` to retrieve the result from:  `https://nuextract.ai/api/structured-extraction/jobs/{structuredExtractionJobId}`  You can test your extraction endpoint in your terminal using this command-line example with curl (make sure that you replace values of `STRUCTURED_PROJECT_ID` and `NUEXTRACT_API_KEY`):  ```bash NUEXTRACT_API_KEY=\"_your_api_key_here_\"; \\ STRUCTURED_PROJECT_ID=\"a24fd84a-44ab-4fd4-95a9-bebd46e4768b\"; \\ JOB_ID=$(curl \"https://nuextract.ai/api/structured-extraction/${STRUCTURED_PROJECT_ID}/jobs\" \\   -X POST \\   -H \"Authorization: Bearer ${NUEXTRACT_API_KEY}\" \\   -F \"file=@${FILE_NAME}\" | jq -r '.jobId')  curl \"https://nuextract.ai/api/structured-extraction/jobs/${JOB_ID}\" \\   -H \"Authorization: Bearer ${NUEXTRACT_API_KEY}\" ```  You can also use the [Python SDK](https://github.com/numindai/nuextract-platform-sdk#documentation), by replacing the `project_id`, `api_key` and request values in the following code:  ```python import asyncio from numind import NuMindAsync  client = NuMindAsync(api_key=api_key) requests = [{}]  async def main():     return [         await client.extract_structured_data(project_id, **request_kwargs)         for request_kwargs in requests     ]  responses = asyncio.run(main()) ```  ## Using the Platform via API  Everything you can do on the web platform can be done via API -  check the [user guide](https://www.notion.so/User-Guide-17c16b1df8c580d3a579ebfb24ddbea7?pvs=21) to learn about how the platform works.  This can be useful to create projects automatically, or to make your production more robust for example.  ### Main resources  - **Structured Extraction Project** - user project for structured extraction, identified by `structuredProjectId` - **Content Extraction Project** - user project for content extraction, identified by `contentProjectId` - **File** - uploaded file,  identified by `fileId`, stored up to two weeks if not tied to an **Example** - **Document** - internal representation of a document, identified by `documentId`, created from a File, stored up to two weeks if not tied to an Example - **Example** - document-extraction pair given to teach NuExtract, identified by `structuredExampleId`, created from a Document - **Job** - asynchronous extraction task, identified by `structuredExtractionJobId`  ### Most common API operations  #### Structured extraction  - Creating a **Structured Extraction Project** via `POST /api/structured-extraction` - Changing the template of a **Structured Extraction Project** via `PATCH /api/structured-extraction/{structuredProjectId}` - Changing settings of a **Structured Extraction Project** via `PATCH /api/structured-extraction/{structuredProjectId}/settings` - Uploading a file to a **File** via `POST /api/files` (up to 2 weeks storage) - Starting a structured extraction **Job** via `POST /api/structured-extraction/{structuredProjectId}/jobs` - Reading a structured extraction **Job** result via `GET /api/structured-extraction/jobs/{structuredExtractionJobId}` - Starting a localization **Job** from a completed structured extraction via `POST /api/localization/jobs/from-extraction/{sourceJobId}` - Starting a localization **Job** from a document and extraction JSON via `POST /api/localization/jobs/document/{documentId}` - Starting a localization **Job** from an uploaded file and extraction JSON via multipart `POST /api/localization/jobs` - Reading localization via `GET /api/localization/jobs/{localizationJobId}` (check progress with `GET /api/jobs/{localizationJobId}/status`) - Starting a confidence scoring **Job** from a completed structured extraction via `POST /api/confidence-scoring/jobs/from-extraction/{sourceJobId}` - Starting a confidence scoring **Job** from a document, template and extraction JSON via `POST /api/confidence-scoring/jobs/document/{documentId}` - Starting a confidence scoring **Job** from an uploaded file, template and extraction JSON via multipart `POST /api/confidence-scoring/jobs` - Reading confidence scores via `GET /api/confidence-scoring/jobs/{confidenceJobId}` (check progress with `GET /api/jobs/{confidenceJobId}/status`) - Adding an **Example** to a **Structured Extraction Project** via `POST /api/structured-extraction/{structuredProjectId}/examples`  #### Content extraction  - Creating a **Content Extraction Project** via `POST /api/content-extraction` - Changing settings of a **Content Extraction Project** via `PATCH /api/content-extraction/{contentProjectId}/settings` - Uploading a file to a **File** via `POST /api/files` (up to 2 weeks storage) - Starting a content extraction **Job** via `POST /api/content-extraction/jobs` - Reading a content extraction **Job** result via `GET /api/content-extraction/jobs/{contentExtractionJobId}`  ## Testing with a temporary authorization  This documentation allows you to directly test the API. From the [platform API reference](https://nuextract.ai/doc), requests use your session automatically. Otherwise, click on \"Authorize\", then on \"Authorize\" under `oauth2Auth`, and sign in. You can then open an API endpoint, e.g. `POST /api/structured-extraction/{structuredProjectId}/jobs`, press “Try it out”, fill out the body, and press “Execute” to start a job.

The version of the OpenAPI document:
Generated by OpenAPI Generator (https://openapi-generator.tech)

Do not edit the class manually.
"""  # noqa: E501

from __future__ import annotations

import json
import pprint
import re  # noqa: F401
from typing import Annotated, Any, ClassVar, Dict, List, Optional, Set, Union

from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictStr
from pydantic_core import to_jsonable_python
from typing_extensions import Self

from numind.models.content_project_settings_response_image_width import (
    ContentProjectSettingsResponseImageWidth,
)
from numind.models.content_project_settings_response_rasterization_dpi import (
    ContentProjectSettingsResponseRasterizationDPI,
)
from numind.models.content_project_settings_response_top_k import (
    ContentProjectSettingsResponseTopK,
)


class StructuredSettingsPatch(BaseModel):
    """
    StructuredSettingsPatch
    """

    temperature: Optional[
        Union[
            Annotated[float, Field(le=2.0, strict=True, ge=0.0)],
            Annotated[int, Field(le=2, strict=True, ge=0)],
        ]
    ] = Field(
        default=None,
        description="Model temperature. Controls output diversity. Ranges between 0 and 2.",
    )
    top_p: Optional[
        Union[
            Annotated[float, Field(le=1.0, strict=True, ge=0.5)],
            Annotated[int, Field(le=1, strict=True, ge=1)],
        ]
    ] = Field(
        default=None,
        description="Cumulative probability threshold for token sampling, from 0.5 to 1 inclusive.",
        alias="topP",
    )
    top_k: Optional[ContentProjectSettingsResponseTopK] = Field(
        default=None, alias="topK"
    )
    rasterization_dpi: Optional[ContentProjectSettingsResponseRasterizationDPI] = Field(
        default=None, alias="rasterizationDPI"
    )
    image_width: Optional[ContentProjectSettingsResponseImageWidth] = Field(
        default=None, alias="imageWidth"
    )
    preferred_modality: Optional[StrictStr] = Field(
        default=None,
        description="Preferred document modality: image, text, or image_and_text. Falls back to the available modalities when the preferred kind is absent.",
        alias="preferredModality",
    )
    max_output_tokens: Optional[StrictStr] = Field(
        default=None,
        description="Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled.",
        alias="maxOutputTokens",
    )
    max_example_token_number: Optional[
        Annotated[int, Field(le=130000, strict=True, ge=0)]
    ] = Field(
        default=None,
        description="Maximum number of tokens allocated to smart examples. Must be between 0 and 130000, within the model's context window.",
        alias="maxExampleTokenNumber",
    )
    max_example_number: Optional[StrictStr] = Field(
        default=None,
        description="Maximum number of examples to use. Given as a string: 0 for no examples, a positive integer string for a limit, or Unlimited for no count limit.",
        alias="maxExampleNumber",
    )
    min_example_similarity: Optional[
        Union[
            Annotated[float, Field(le=1.0, strict=True, ge=0.0)],
            Annotated[int, Field(le=1, strict=True, ge=0)],
        ]
    ] = Field(
        default=None,
        description="Minimum similarity between the document and the examples. Must be between 0 and 1. Set to 0 for any similarity and 1 for exact match.",
        alias="minExampleSimilarity",
    )
    enable_thinking: Optional[StrictBool] = Field(
        default=None, description="Enable thinking/reasoning.", alias="enableThinking"
    )
    thinking_token_budget: Optional[StrictStr] = Field(
        default=None,
        description="Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled.",
        alias="thinkingTokenBudget",
    )
    loop_detection: Optional[StrictBool] = Field(
        default=None,
        description="Stop the generation when the model repeats itself.",
        alias="loopDetection",
    )
    random_seed: Optional[StrictStr] = Field(
        default=None,
        description="Inference seed setting. Use a string containing a 64-bit integer for a fixed seed, or `random` to generate one for each inference.",
        alias="randomSeed",
    )
    confidence_recalibration_temperature: Optional[
        Union[
            Annotated[float, Field(le=10.0, strict=True, gt=0.0)],
            Annotated[int, Field(le=10, strict=True, gt=0)],
        ]
    ] = Field(
        default=None,
        description="Must be greater than 0 and at most 10. The default (1.0) leaves scores unchanged. Lower values move scores toward 0.5 and higher values push them toward 0 or 1.",
        alias="confidenceRecalibrationTemperature",
    )
    __properties: ClassVar[List[str]] = [
        "temperature",
        "topP",
        "topK",
        "rasterizationDPI",
        "imageWidth",
        "preferredModality",
        "maxOutputTokens",
        "maxExampleTokenNumber",
        "maxExampleNumber",
        "minExampleSimilarity",
        "enableThinking",
        "thinkingTokenBudget",
        "loopDetection",
        "randomSeed",
        "confidenceRecalibrationTemperature",
    ]

    model_config = ConfigDict(
        validate_by_name=True,
        validate_by_alias=True,
        validate_assignment=True,
        protected_namespaces=(),
    )

    def to_str(self) -> str:
        """Returns the string representation of the model using alias"""
        return pprint.pformat(self.model_dump(by_alias=True))

    def to_json(self) -> str:
        """Returns the JSON representation of the model using alias"""
        return json.dumps(to_jsonable_python(self.to_dict()))

    @classmethod
    def from_json(cls, json_str: str) -> Optional[Self]:
        """Create an instance of StructuredSettingsPatch from a JSON string"""
        return cls.from_dict(json.loads(json_str))

    def to_dict(self) -> Dict[str, Any]:
        """
        Return the dictionary representation of the model using alias.

        This has the following differences from calling pydantic's
        `self.model_dump(by_alias=True)`:

        * `None` is only added to the output dict for nullable fields that
          were set at model initialization. Other fields with value `None`
          are ignored.
        """
        excluded_fields: Set[str] = set([])

        _dict = self.model_dump(
            by_alias=True,
            exclude=excluded_fields,
            exclude_none=True,
        )
        # override the default output from pydantic by calling `to_dict()` of top_k
        if self.top_k:
            _dict["topK"] = self.top_k.to_dict()
        # override the default output from pydantic by calling `to_dict()` of rasterization_dpi
        if self.rasterization_dpi:
            _dict["rasterizationDPI"] = self.rasterization_dpi.to_dict()
        # override the default output from pydantic by calling `to_dict()` of image_width
        if self.image_width:
            _dict["imageWidth"] = self.image_width.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of StructuredSettingsPatch from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate(
            {
                "temperature": obj.get("temperature"),
                "topP": obj.get("topP"),
                "topK": ContentProjectSettingsResponseTopK.from_dict(obj["topK"])
                if obj.get("topK") is not None
                else None,
                "rasterizationDPI": ContentProjectSettingsResponseRasterizationDPI.from_dict(
                    obj["rasterizationDPI"]
                )
                if obj.get("rasterizationDPI") is not None
                else None,
                "imageWidth": ContentProjectSettingsResponseImageWidth.from_dict(
                    obj["imageWidth"]
                )
                if obj.get("imageWidth") is not None
                else None,
                "preferredModality": obj.get("preferredModality"),
                "maxOutputTokens": obj.get("maxOutputTokens"),
                "maxExampleTokenNumber": obj.get("maxExampleTokenNumber"),
                "maxExampleNumber": obj.get("maxExampleNumber"),
                "minExampleSimilarity": obj.get("minExampleSimilarity"),
                "enableThinking": obj.get("enableThinking"),
                "thinkingTokenBudget": obj.get("thinkingTokenBudget"),
                "loopDetection": obj.get("loopDetection"),
                "randomSeed": obj.get("randomSeed"),
                "confidenceRecalibrationTemperature": obj.get(
                    "confidenceRecalibrationTemperature"
                ),
            }
        )
        return _obj

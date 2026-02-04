from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Forms(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    embed_url_token: Optional[str]=None
    config_json: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadForms(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    embed_url_token: Optional[str]=None
    config_json: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Submissions(BaseModel):
    form_id: Optional[Union[int, float]]=None
    assigned_user_id: Optional[Union[int, float]]=None
    data_json: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadSubmissions(BaseModel):
    form_id: Optional[Union[int, float]]=None
    assigned_user_id: Optional[Union[int, float]]=None
    data_json: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PutUsersId(BaseModel):
    id: Any = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostForms(BaseModel):
    user_id: Optional[Any]=None
    name: Optional[str]=None
    embed_url_token: Optional[str]=None
    config_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSubmissionsId(BaseModel):
    id: Any = Field(...)
    form_id: Optional[Any]=None
    assigned_user_id: Optional[Any]=None
    data_json: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSubmissions(BaseModel):
    form_id: Optional[Any]=None
    assigned_user_id: Optional[Any]=None
    data_json: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutFormsId(BaseModel):
    id: Any = Field(...)
    user_id: Optional[Any]=None
    name: Optional[str]=None
    embed_url_token: Optional[str]=None
    config_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFormsIdQueryParams(BaseModel):
    """Query parameter validation for get_forms_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSubmissionsIdQueryParams(BaseModel):
    """Query parameter validation for get_submissions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSubmissionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_submissions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFormsIdQueryParams(BaseModel):
    """Query parameter validation for delete_forms_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True

from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class CelestialBodies(BaseModel):
    name: Optional[str]=None
    type: Optional[str]=None
    radius: Optional[float]=None
    texture_url: Optional[str]=None


class ReadCelestialBodies(BaseModel):
    name: Optional[str]=None
    type: Optional[str]=None
    radius: Optional[float]=None
    texture_url: Optional[str]=None
    class Config:
        from_attributes = True


class Missions(BaseModel):
    name: Optional[str]=None
    agency: Optional[str]=None
    status: Optional[str]=None
    destination_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadMissions(BaseModel):
    name: Optional[str]=None
    agency: Optional[str]=None
    status: Optional[str]=None
    destination_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Spacecraft(BaseModel):
    mission_id: Optional[Union[int, float]]=None
    model_url: Optional[str]=None
    velocity: Optional[float]=None
    position_json: Optional[str]=None


class ReadSpacecraft(BaseModel):
    mission_id: Optional[Union[int, float]]=None
    model_url: Optional[str]=None
    velocity: Optional[float]=None
    position_json: Optional[str]=None
    class Config:
        from_attributes = True


class Trajectories(BaseModel):
    mission_id: Optional[Union[int, float]]=None
    path_data: Optional[str]=None
    is_active: Optional[Union[int, float]]=None


class ReadTrajectories(BaseModel):
    mission_id: Optional[Union[int, float]]=None
    path_data: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True




class PostTrajectories(BaseModel):
    mission_id: Optional[Union[int, float]]=None
    path_data: Optional[str]=None
    is_active: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutTrajectoriesId(BaseModel):
    id: Union[int, float] = Field(...)
    mission_id: Optional[Union[int, float]]=None
    path_data: Optional[str]=None
    is_active: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostSpacecraft(BaseModel):
    mission_id: Optional[Union[int, float]]=None
    model_url: Optional[str]=None
    velocity: Optional[Any]=None
    position_json: Optional[str]=None

    class Config:
        from_attributes = True



class PutSpacecraftId(BaseModel):
    id: Union[int, float] = Field(...)
    mission_id: Optional[Union[int, float]]=None
    model_url: Optional[str]=None
    velocity: Optional[Any]=None
    position_json: Optional[str]=None

    class Config:
        from_attributes = True



class PutCelestialBodiesId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    type: Optional[str]=None
    radius: Optional[Any]=None
    texture_url: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMissions(BaseModel):
    name: Optional[str]=None
    agency: Optional[str]=None
    status: Optional[str]=None
    destination_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMissionsId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    agency: Optional[str]=None
    status: Optional[str]=None
    destination_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMissionsIdCopy(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    agency: Optional[str]=None
    status: Optional[str]=None
    destination_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMissionsIdCopy2(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    agency: Optional[str]=None
    status: Optional[str]=None
    destination_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCelestialBodies(BaseModel):
    name: Optional[str]=None
    type: Optional[str]=None
    radius: Optional[str]=None
    texture_url: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetTrajectoriesIdQueryParams(BaseModel):
    """Query parameter validation for get_trajectories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSpacecraftIdQueryParams(BaseModel):
    """Query parameter validation for get_spacecraft_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTrajectoriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_trajectories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCelestialBodiesIdQueryParams(BaseModel):
    """Query parameter validation for get_celestial_bodies_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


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


class GetMissionsIdQueryParams(BaseModel):
    """Query parameter validation for get_missions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSpacecraftIdQueryParams(BaseModel):
    """Query parameter validation for delete_spacecraft_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCelestialBodiesIdQueryParams(BaseModel):
    """Query parameter validation for delete_celestial_bodies_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMissionsId7QueryParams(BaseModel):
    """Query parameter validation for delete_missions_id_7"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMissionsQueryParams(BaseModel):
    """Query parameter validation for get_missions"""
    system_prompt: Optional[str] = Field(None)
    user_prompt: Optional[str] = Field(None)

    class Config:
        populate_by_name = True


class GetAgentCodeblockQueryParams(BaseModel):
    """Query parameter validation for get_agent_codeblock"""
    system_prompt: Optional[str] = Field(None)
    user_prompt: Optional[str] = Field(None)

    class Config:
        populate_by_name = True


class PostAiAgentQueryParams(BaseModel):
    """Query parameter validation for post_ai_agent"""
    system_prompt: Optional[str] = Field(None)
    user_prompt: Optional[str] = Field(None)

    class Config:
        populate_by_name = True

from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import os
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv
import asyncio
import threading
import time


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_trajectories(request: Request, db: Session):

    query = db.query(models.Trajectories)

    trajectories_all = query.all()
    trajectories_all = (
        [new_data.to_dict() for new_data in trajectories_all]
        if trajectories_all
        else trajectories_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trajectories_all": trajectories_all},
    }
    return res


async def get_trajectories_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Trajectories)
    query = query.filter(and_(models.Trajectories.id == id))

    trajectories_one = query.first()

    trajectories_one = (
        (
            trajectories_one.to_dict()
            if hasattr(trajectories_one, "to_dict")
            else vars(trajectories_one)
        )
        if trajectories_one
        else trajectories_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trajectories_one": trajectories_one},
    }
    return res


async def post_trajectories(
    request: Request,
    db: Session,
    raw_data: schemas.PostTrajectories,
):
    mission_id: Union[int, float] = raw_data.mission_id
    path_data: str = raw_data.path_data
    is_active: Union[int, float] = raw_data.is_active

    record_to_be_added = {
        "is_active": is_active,
        "path_data": path_data,
        "mission_id": mission_id,
    }
    new_trajectories = models.Trajectories(**record_to_be_added)
    db.add(new_trajectories)
    db.commit()
    # db.refresh(new_trajectories)
    trajectories_inserted_record = new_trajectories.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trajectories_inserted_record": trajectories_inserted_record},
    }
    return res


async def put_trajectories_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTrajectoriesId,
):
    id: Union[int, float] = raw_data.id
    mission_id: Union[int, float] = raw_data.mission_id
    path_data: str = raw_data.path_data
    is_active: Union[int, float] = raw_data.is_active

    query = db.query(models.Trajectories)
    query = query.filter(and_(models.Trajectories.id == id))
    trajectories_edited_record = query.first()

    if trajectories_edited_record:
        for key, value in {
            "id": id,
            "is_active": is_active,
            "path_data": path_data,
            "mission_id": mission_id,
        }.items():
            setattr(trajectories_edited_record, key, value)

        db.commit()

        # db.refresh(trajectories_edited_record)

        trajectories_edited_record = (
            trajectories_edited_record.to_dict()
            if hasattr(trajectories_edited_record, "to_dict")
            else vars(trajectories_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trajectories_edited_record": trajectories_edited_record},
    }
    return res


async def get_spacecraft(request: Request, db: Session):

    query = db.query(models.Spacecraft)

    spacecraft_all = query.all()
    spacecraft_all = (
        [new_data.to_dict() for new_data in spacecraft_all]
        if spacecraft_all
        else spacecraft_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"spacecraft_all": spacecraft_all},
    }
    return res


async def get_spacecraft_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Spacecraft)
    query = query.filter(and_(models.Spacecraft.id == id))

    spacecraft_one = query.first()

    spacecraft_one = (
        (
            spacecraft_one.to_dict()
            if hasattr(spacecraft_one, "to_dict")
            else vars(spacecraft_one)
        )
        if spacecraft_one
        else spacecraft_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"spacecraft_one": spacecraft_one},
    }
    return res


async def post_spacecraft(
    request: Request,
    db: Session,
    raw_data: schemas.PostSpacecraft,
):
    mission_id: Union[int, float] = raw_data.mission_id
    model_url: str = raw_data.model_url
    velocity: float = raw_data.velocity
    position_json: str = raw_data.position_json

    record_to_be_added = {
        "velocity": velocity,
        "model_url": model_url,
        "mission_id": mission_id,
        "position_json": position_json,
    }
    new_spacecraft = models.Spacecraft(**record_to_be_added)
    db.add(new_spacecraft)
    db.commit()
    # db.refresh(new_spacecraft)
    spacecraft_inserted_record = new_spacecraft.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"spacecraft_inserted_record": spacecraft_inserted_record},
    }
    return res


async def put_spacecraft_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutSpacecraftId,
):
    id: Union[int, float] = raw_data.id
    mission_id: Union[int, float] = raw_data.mission_id
    model_url: str = raw_data.model_url
    velocity: float = raw_data.velocity
    position_json: str = raw_data.position_json

    query = db.query(models.Spacecraft)
    query = query.filter(and_(models.Spacecraft.id == id))
    spacecraft_edited_record = query.first()

    if spacecraft_edited_record:
        for key, value in {
            "id": id,
            "velocity": velocity,
            "model_url": model_url,
            "mission_id": mission_id,
            "position_json": position_json,
        }.items():
            setattr(spacecraft_edited_record, key, value)

        db.commit()

        # db.refresh(spacecraft_edited_record)

        spacecraft_edited_record = (
            spacecraft_edited_record.to_dict()
            if hasattr(spacecraft_edited_record, "to_dict")
            else vars(spacecraft_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"spacecraft_edited_record": spacecraft_edited_record},
    }
    return res


async def delete_trajectories_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Trajectories)
    query = query.filter(and_(models.Trajectories.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        trajectories_deleted = record_to_delete.to_dict()
    else:
        trajectories_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trajectories_deleted": trajectories_deleted},
    }
    return res


async def get_celestial_bodies(request: Request, db: Session):

    query = db.query(models.CelestialBodies)

    celestial_bodies_all = query.all()
    celestial_bodies_all = (
        [new_data.to_dict() for new_data in celestial_bodies_all]
        if celestial_bodies_all
        else celestial_bodies_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"celestial_bodies_all": celestial_bodies_all},
    }
    return res


async def get_celestial_bodies_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.CelestialBodies)
    query = query.filter(and_(models.CelestialBodies.id == id))

    celestial_bodies_one = query.first()

    celestial_bodies_one = (
        (
            celestial_bodies_one.to_dict()
            if hasattr(celestial_bodies_one, "to_dict")
            else vars(celestial_bodies_one)
        )
        if celestial_bodies_one
        else celestial_bodies_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"celestial_bodies_one": celestial_bodies_one},
    }
    return res


async def put_celestial_bodies_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCelestialBodiesId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    type: str = raw_data.type
    radius: float = raw_data.radius
    texture_url: str = raw_data.texture_url

    query = db.query(models.CelestialBodies)
    query = query.filter(and_(models.CelestialBodies.id == id))
    celestial_bodies_edited_record = query.first()

    if celestial_bodies_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "type": type,
            "radius": radius,
            "texture_url": texture_url,
        }.items():
            setattr(celestial_bodies_edited_record, key, value)

        db.commit()

        # db.refresh(celestial_bodies_edited_record)

        celestial_bodies_edited_record = (
            celestial_bodies_edited_record.to_dict()
            if hasattr(celestial_bodies_edited_record, "to_dict")
            else vars(celestial_bodies_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"celestial_bodies_edited_record": celestial_bodies_edited_record},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_missions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Missions)
    query = query.filter(and_(models.Missions.id == id))

    missions_one = query.first()

    missions_one = (
        (
            missions_one.to_dict()
            if hasattr(missions_one, "to_dict")
            else vars(missions_one)
        )
        if missions_one
        else missions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"missions_one": missions_one},
    }
    return res


async def post_missions(
    request: Request,
    db: Session,
    raw_data: schemas.PostMissions,
):
    name: str = raw_data.name
    agency: str = raw_data.agency
    status: str = raw_data.status
    destination_id: Union[int, float] = raw_data.destination_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "agency": agency,
        "status": status,
        "created_at_dt": created_at_dt,
        "destination_id": destination_id,
    }
    new_missions = models.Missions(**record_to_be_added)
    db.add(new_missions)
    db.commit()
    # db.refresh(new_missions)
    missions_inserted_record = new_missions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"missions_inserted_record": missions_inserted_record},
    }
    return res


async def put_missions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMissionsId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    agency: str = raw_data.agency
    status: str = raw_data.status
    destination_id: Union[int, float] = raw_data.destination_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Missions)
    query = query.filter(and_(models.Missions.id == id))
    missions_edited_record = query.first()

    if missions_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "agency": agency,
            "status": status,
            "created_at_dt": created_at_dt,
            "destination_id": destination_id,
        }.items():
            setattr(missions_edited_record, key, value)

        db.commit()

        # db.refresh(missions_edited_record)

        missions_edited_record = (
            missions_edited_record.to_dict()
            if hasattr(missions_edited_record, "to_dict")
            else vars(missions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"missions_edited_record": missions_edited_record},
    }
    return res


async def delete_spacecraft_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Spacecraft)
    query = query.filter(and_(models.Spacecraft.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        spacecraft_deleted = record_to_delete.to_dict()
    else:
        spacecraft_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"spacecraft_deleted": spacecraft_deleted},
    }
    return res


async def delete_celestial_bodies_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.CelestialBodies)
    query = query.filter(and_(models.CelestialBodies.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        celestial_bodies_deleted = record_to_delete.to_dict()
    else:
        celestial_bodies_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"celestial_bodies_deleted": celestial_bodies_deleted},
    }
    return res


async def put_missions_id_copy(
    request: Request,
    db: Session,
    raw_data: schemas.PutMissionsIdCopy,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    agency: str = raw_data.agency
    status: str = raw_data.status
    destination_id: Union[int, float] = raw_data.destination_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Missions)
    query = query.filter(and_(models.Missions.id == id))
    missions_edited_record = query.first()

    if missions_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "agency": agency,
            "status": status,
            "created_at_dt": created_at_dt,
            "destination_id": destination_id,
        }.items():
            setattr(missions_edited_record, key, value)

        db.commit()

        # db.refresh(missions_edited_record)

        missions_edited_record = (
            missions_edited_record.to_dict()
            if hasattr(missions_edited_record, "to_dict")
            else vars(missions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"missions_edited_record": missions_edited_record},
    }
    return res


async def delete_missions_id_7(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Missions)
    query = query.filter(and_(models.Missions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        missions_deleted = record_to_delete.to_dict()
    else:
        missions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"missions_deleted": missions_deleted},
    }
    return res


async def put_missions_id_copy_2(
    request: Request,
    db: Session,
    raw_data: schemas.PutMissionsIdCopy2,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    agency: str = raw_data.agency
    status: str = raw_data.status
    destination_id: Union[int, float] = raw_data.destination_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Missions)
    query = query.filter(and_(models.Missions.id == id))
    missions_edited_record = query.first()

    if missions_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "agency": agency,
            "status": status,
            "created_at_dt": created_at_dt,
            "destination_id": destination_id,
        }.items():
            setattr(missions_edited_record, key, value)

        db.commit()

        # db.refresh(missions_edited_record)

        missions_edited_record = (
            missions_edited_record.to_dict()
            if hasattr(missions_edited_record, "to_dict")
            else vars(missions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"missions_edited_record": missions_edited_record},
    }
    return res


async def get_userid(request: Request, db: Session):
    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
    }
    return res


async def post_celestial_bodies(
    request: Request,
    db: Session,
    raw_data: schemas.PostCelestialBodies,
):
    name: str = raw_data.name
    type: str = raw_data.type
    radius: str = raw_data.radius
    texture_url: str = raw_data.texture_url

    record_to_be_added = {
        "name": name,
        "type": type,
        "radius": radius,
        "texture_url": texture_url,
    }
    new_celestial_bodies = models.CelestialBodies(**record_to_be_added)
    db.add(new_celestial_bodies)
    db.commit()
    # db.refresh(new_celestial_bodies)
    celestial_bodies_inserted_record = new_celestial_bodies.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"celestial_bodies_inserted_record": celestial_bodies_inserted_record},
    }
    return res


async def get_missions(
    request: Request, db: Session, system_prompt: str, user_prompt: str
):

    query = db.query(models.Missions)

    missions_all = query.all()
    missions_all = (
        [new_data.to_dict() for new_data in missions_all]
        if missions_all
        else missions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"missions_all": missions_all, "output_prompt": user_prompt},
    }
    return res


async def get_agent_codeblock(
    request: Request, db: Session, system_prompt: str, user_prompt: str
):

    # Unrecognized code block: Agent Codeblock
    # Type: agent_operations, ID: 55551edd-2c8f-4cf5-86f1-0a3c7d837bc5
    # Comment: qwqw
    pass  # TODO: Implement Agent Codeblock code block

    def _delayed_func():
        time.sleep(120)
        db = SessionLocal()
        try:
            pass
        finally:
            db.close()

    _thread = threading.Thread(target=_delayed_func, daemon=True)
    _thread.start()

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"output": request.headers.get("sec-ch-ua")},
    }
    return res


async def post_ai_agent(
    request: Request, db: Session, system_prompt: str, user_prompt: str
):

    # Agent codeblock testing phase
    from passlib.hash import md5_crypt

    return_variable_name = md5_crypt.hash(system_prompt)

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"return": return_variable_name},
    }
    return res

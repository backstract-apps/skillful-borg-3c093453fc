from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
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


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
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


async def get_forms_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Forms)
    query = query.filter(and_(models.Forms.id == id))

    forms_one = query.first()

    forms_one = (
        (forms_one.to_dict() if hasattr(forms_one, "to_dict") else vars(forms_one))
        if forms_one
        else forms_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"forms_one": forms_one},
    }
    return res


async def post_forms(
    request: Request,
    db: Session,
    raw_data: schemas.PostForms,
):
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    embed_url_token: str = raw_data.embed_url_token
    config_json: str = raw_data.config_json
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "user_id": user_id,
        "config_json": config_json,
        "created_at_dt": created_at_dt,
        "embed_url_token": embed_url_token,
    }
    new_forms = models.Forms(**record_to_be_added)
    db.add(new_forms)
    db.commit()
    # db.refresh(new_forms)
    forms_inserted_record = new_forms.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"forms_inserted_record": forms_inserted_record},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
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


async def get_submissions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Submissions)
    query = query.filter(and_(models.Submissions.id == id))

    submissions_one = query.first()

    submissions_one = (
        (
            submissions_one.to_dict()
            if hasattr(submissions_one, "to_dict")
            else vars(submissions_one)
        )
        if submissions_one
        else submissions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"submissions_one": submissions_one},
    }
    return res


async def put_submissions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutSubmissionsId,
):
    id: Union[int, float] = raw_data.id
    form_id: Union[int, float] = raw_data.form_id
    assigned_user_id: Union[int, float] = raw_data.assigned_user_id
    data_json: str = raw_data.data_json
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Submissions)
    query = query.filter(and_(models.Submissions.id == id))
    submissions_edited_record = query.first()

    if submissions_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "form_id": form_id,
            "data_json": data_json,
            "created_at_dt": created_at_dt,
            "assigned_user_id": assigned_user_id,
        }.items():
            setattr(submissions_edited_record, key, value)

        db.commit()

        # db.refresh(submissions_edited_record)

        submissions_edited_record = (
            submissions_edited_record.to_dict()
            if hasattr(submissions_edited_record, "to_dict")
            else vars(submissions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"submissions_edited_record": submissions_edited_record},
    }
    return res


async def get_submissions(request: Request, db: Session):

    query = db.query(models.Submissions)

    submissions_all = query.all()
    submissions_all = (
        [new_data.to_dict() for new_data in submissions_all]
        if submissions_all
        else submissions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"submissions_all": submissions_all},
    }
    return res


async def get_forms(request: Request, db: Session):

    query = db.query(models.Forms)

    forms_all = query.all()
    forms_all = (
        [new_data.to_dict() for new_data in forms_all] if forms_all else forms_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"forms_all": forms_all},
    }
    return res


async def delete_submissions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Submissions)
    query = query.filter(and_(models.Submissions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        submissions_deleted = record_to_delete.to_dict()
    else:
        submissions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"submissions_deleted": submissions_deleted},
    }
    return res


async def post_submissions(
    request: Request,
    db: Session,
    raw_data: schemas.PostSubmissions,
):
    form_id: Union[int, float] = raw_data.form_id
    assigned_user_id: Union[int, float] = raw_data.assigned_user_id
    data_json: str = raw_data.data_json
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "form_id": form_id,
        "data_json": data_json,
        "created_at_dt": created_at_dt,
        "assigned_user_id": assigned_user_id,
    }
    new_submissions = models.Submissions(**record_to_be_added)
    db.add(new_submissions)
    db.commit()
    # db.refresh(new_submissions)
    submissions_inserted_record = new_submissions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"submissions_inserted_record": submissions_inserted_record},
    }
    return res


async def put_forms_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutFormsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    embed_url_token: str = raw_data.embed_url_token
    config_json: str = raw_data.config_json
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Forms)
    query = query.filter(and_(models.Forms.id == id))
    forms_edited_record = query.first()

    if forms_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "user_id": user_id,
            "config_json": config_json,
            "created_at_dt": created_at_dt,
            "embed_url_token": embed_url_token,
        }.items():
            setattr(forms_edited_record, key, value)

        db.commit()

        # db.refresh(forms_edited_record)

        forms_edited_record = (
            forms_edited_record.to_dict()
            if hasattr(forms_edited_record, "to_dict")
            else vars(forms_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"forms_edited_record": forms_edited_record},
    }
    return res


async def delete_forms_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Forms)
    query = query.filter(and_(models.Forms.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        forms_deleted = record_to_delete.to_dict()
    else:
        forms_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"forms_deleted": forms_deleted},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.MaysonPlatformAuth)
    query = query.filter(and_(models.MaysonPlatformAuth.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.MaysonPlatformAuth)
    query = query.filter(and_(models.MaysonPlatformAuth.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import datetime
    import jwt

    secret_key = """-----BEGIN PRIVATE KEY-----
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
ehrhhFd+zwUWTRIEPFbXJpBOffvMIrY=
-----END PRIVATE KEY-----
"""
    bs_jwt_payload = {
        "exp": int(datetime.datetime.now(datetime.timezone.utc).timestamp() + 43200),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.MaysonPlatformAuth)
    query = query.filter(and_(models.MaysonPlatformAuth.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_mayson_platform_auth = models.MaysonPlatformAuth(**record_to_be_added)
    db.add(new_mayson_platform_auth)
    db.commit()
    # db.refresh(new_mayson_platform_auth)
    post_user_record = new_mayson_platform_auth.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res

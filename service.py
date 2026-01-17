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
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_destinations(db: Session):

    query = db.query(models.Destinations)

    destinations_all = query.all()
    destinations_all = (
        [new_data.to_dict() for new_data in destinations_all]
        if destinations_all
        else destinations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"destinations_all": destinations_all},
    }
    return res


async def post_destinations(db: Session, raw_data: schemas.PostDestinations):
    name: str = raw_data.name
    slug: str = raw_data.slug
    description: str = raw_data.description
    image_url: str = raw_data.image_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "slug": slug,
        "image_url": image_url,
        "description": description,
        "created_at_dt": created_at_dt,
    }
    new_destinations = models.Destinations(**record_to_be_added)
    db.add(new_destinations)
    db.commit()
    # db.refresh(new_destinations)
    destinations_inserted_record = new_destinations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"destinations_inserted_record": destinations_inserted_record},
    }
    return res


async def put_destinations_id(db: Session, raw_data: schemas.PutDestinationsId):
    id: int = raw_data.id
    name: str = raw_data.name
    slug: str = raw_data.slug
    description: str = raw_data.description
    image_url: str = raw_data.image_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Destinations)
    query = query.filter(and_(models.Destinations.id == id))
    destinations_edited_record = query.first()

    if destinations_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "slug": slug,
            "image_url": image_url,
            "description": description,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(destinations_edited_record, key, value)

        db.commit()

        # db.refresh(destinations_edited_record)

        destinations_edited_record = (
            destinations_edited_record.to_dict()
            if hasattr(destinations_edited_record, "to_dict")
            else vars(destinations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"destinations_edited_record": destinations_edited_record},
    }
    return res


async def delete_destinations_id(db: Session, id: int):

    query = db.query(models.Destinations)
    query = query.filter(and_(models.Destinations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        destinations_deleted = record_to_delete.to_dict()
    else:
        destinations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"destinations_deleted": destinations_deleted},
    }
    return res


async def get_tours(db: Session):

    query = db.query(models.Tours)

    tours_all = query.all()
    tours_all = (
        [new_data.to_dict() for new_data in tours_all] if tours_all else tours_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tours_all": tours_all},
    }
    return res


async def post_tours(db: Session, raw_data: schemas.PostTours):
    destination_id: int = raw_data.destination_id
    title: str = raw_data.title
    price_per_person: float = raw_data.price_per_person
    duration_days: int = raw_data.duration_days
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "created_at_dt": created_at_dt,
        "duration_days": duration_days,
        "destination_id": destination_id,
        "price_per_person": price_per_person,
    }
    new_tours = models.Tours(**record_to_be_added)
    db.add(new_tours)
    db.commit()
    # db.refresh(new_tours)
    tours_inserted_record = new_tours.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tours_inserted_record": tours_inserted_record},
    }
    return res


async def put_tours_id(db: Session, raw_data: schemas.PutToursId):
    id: int = raw_data.id
    destination_id: int = raw_data.destination_id
    title: str = raw_data.title
    price_per_person: float = raw_data.price_per_person
    duration_days: int = raw_data.duration_days
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Tours)
    query = query.filter(and_(models.Tours.id == id))
    tours_edited_record = query.first()

    if tours_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "created_at_dt": created_at_dt,
            "duration_days": duration_days,
            "destination_id": destination_id,
            "price_per_person": price_per_person,
        }.items():
            setattr(tours_edited_record, key, value)

        db.commit()

        # db.refresh(tours_edited_record)

        tours_edited_record = (
            tours_edited_record.to_dict()
            if hasattr(tours_edited_record, "to_dict")
            else vars(tours_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tours_edited_record": tours_edited_record},
    }
    return res


async def delete_tours_id(db: Session, id: int):

    query = db.query(models.Tours)
    query = query.filter(and_(models.Tours.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tours_deleted = record_to_delete.to_dict()
    else:
        tours_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tours_deleted": tours_deleted},
    }
    return res


async def get_reviews_id(db: Session, id: int):

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))

    reviews_one = query.first()

    reviews_one = (
        (
            reviews_one.to_dict()
            if hasattr(reviews_one, "to_dict")
            else vars(reviews_one)
        )
        if reviews_one
        else reviews_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_one": reviews_one},
    }
    return res


async def post_reviews(db: Session, raw_data: schemas.PostReviews):
    user_id: int = raw_data.user_id
    tour_id: int = raw_data.tour_id
    rating: int = raw_data.rating
    content: str = raw_data.content
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "rating": rating,
        "content": content,
        "tour_id": tour_id,
        "user_id": user_id,
        "created_at_dt": created_at_dt,
    }
    new_reviews = models.Reviews(**record_to_be_added)
    db.add(new_reviews)
    db.commit()
    # db.refresh(new_reviews)
    reviews_inserted_record = new_reviews.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_inserted_record": reviews_inserted_record},
    }
    return res


async def put_reviews_id(db: Session, raw_data: schemas.PutReviewsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    tour_id: int = raw_data.tour_id
    rating: int = raw_data.rating
    content: str = raw_data.content
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))
    reviews_edited_record = query.first()

    if reviews_edited_record:
        for key, value in {
            "id": id,
            "rating": rating,
            "content": content,
            "tour_id": tour_id,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(reviews_edited_record, key, value)

        db.commit()

        # db.refresh(reviews_edited_record)

        reviews_edited_record = (
            reviews_edited_record.to_dict()
            if hasattr(reviews_edited_record, "to_dict")
            else vars(reviews_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_edited_record": reviews_edited_record},
    }
    return res


async def delete_reviews_id(db: Session, id: int):

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        reviews_deleted = record_to_delete.to_dict()
    else:
        reviews_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_deleted": reviews_deleted},
    }
    return res


async def get_bookings(db: Session):

    query = db.query(models.Bookings)

    bookings_all = query.all()
    bookings_all = (
        [new_data.to_dict() for new_data in bookings_all]
        if bookings_all
        else bookings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_all": bookings_all},
    }
    return res


async def post_bookings(db: Session, raw_data: schemas.PostBookings):
    user_id: int = raw_data.user_id
    tour_id: int = raw_data.tour_id
    departure_date_dt: str = convert_to_datetime(raw_data.departure_date_dt)
    total_price: float = raw_data.total_price
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "tour_id": tour_id,
        "user_id": user_id,
        "total_price": total_price,
        "created_at_dt": created_at_dt,
        "departure_date_dt": departure_date_dt,
    }
    new_bookings = models.Bookings(**record_to_be_added)
    db.add(new_bookings)
    db.commit()
    # db.refresh(new_bookings)
    bookings_inserted_record = new_bookings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_inserted_record": bookings_inserted_record},
    }
    return res


async def put_bookings_id(db: Session, raw_data: schemas.PutBookingsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    tour_id: int = raw_data.tour_id
    departure_date_dt: str = convert_to_datetime(raw_data.departure_date_dt)
    total_price: float = raw_data.total_price
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))
    bookings_edited_record = query.first()

    if bookings_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "tour_id": tour_id,
            "user_id": user_id,
            "total_price": total_price,
            "created_at_dt": created_at_dt,
            "departure_date_dt": departure_date_dt,
        }.items():
            setattr(bookings_edited_record, key, value)

        db.commit()

        # db.refresh(bookings_edited_record)

        bookings_edited_record = (
            bookings_edited_record.to_dict()
            if hasattr(bookings_edited_record, "to_dict")
            else vars(bookings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_edited_record": bookings_edited_record},
    }
    return res


async def delete_bookings_id(db: Session, id: int):

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        bookings_deleted = record_to_delete.to_dict()
    else:
        bookings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_deleted": bookings_deleted},
    }
    return res


async def get_reviews(db: Session):

    query = db.query(models.Reviews)

    reviews_all = query.all()
    reviews_all = (
        [new_data.to_dict() for new_data in reviews_all] if reviews_all else reviews_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_all": reviews_all},
    }
    return res


async def get_destinations_id(db: Session, id: int):

    query = db.query(models.Destinations)
    query = query.filter(and_(models.Destinations.id == id))

    destinations_one = query.first()

    destinations_one = (
        (
            destinations_one.to_dict()
            if hasattr(destinations_one, "to_dict")
            else vars(destinations_one)
        )
        if destinations_one
        else destinations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"destinations_one": destinations_one},
    }
    return res


async def get_users(db: Session):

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


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    phone_number: str = raw_data.phone_number
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "first_name": first_name,
        "phone_number": phone_number,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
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


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    phone_number: str = raw_data.phone_number
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "first_name": first_name,
            "phone_number": phone_number,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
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


async def delete_users_id(db: Session, id: int):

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


async def get_bookings_id(db: Session, id: int):

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))

    bookings_one = query.first()

    bookings_one = (
        (
            bookings_one.to_dict()
            if hasattr(bookings_one, "to_dict")
            else vars(bookings_one)
        )
        if bookings_one
        else bookings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_one": bookings_one},
    }
    return res


async def get_tours_id(db: Session, id: int):

    query = db.query(models.Tours)
    query = query.filter(and_(models.Tours.id == id))

    tours_one = query.first()

    tours_one = (
        (tours_one.to_dict() if hasattr(tours_one, "to_dict") else vars(tours_one))
        if tours_one
        else tours_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tours_one": tours_one},
    }
    return res


async def get_users_id(db: Session, id: int):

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

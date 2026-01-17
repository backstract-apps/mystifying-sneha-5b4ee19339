from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Destinations(BaseModel):
    name: Optional[str]=None
    slug: Optional[str]=None
    description: Optional[str]=None
    image_url: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadDestinations(BaseModel):
    name: Optional[str]=None
    slug: Optional[str]=None
    description: Optional[str]=None
    image_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Tours(BaseModel):
    destination_id: Optional[int]=None
    title: Optional[str]=None
    price_per_person: Optional[float]=None
    duration_days: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadTours(BaseModel):
    destination_id: Optional[int]=None
    title: Optional[str]=None
    price_per_person: Optional[float]=None
    duration_days: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    phone_number: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    phone_number: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Bookings(BaseModel):
    user_id: Optional[int]=None
    tour_id: Optional[int]=None
    departure_date_dt: Optional[Any]=None
    total_price: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadBookings(BaseModel):
    user_id: Optional[int]=None
    tour_id: Optional[int]=None
    departure_date_dt: Optional[Any]=None
    total_price: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Reviews(BaseModel):
    user_id: Optional[int]=None
    tour_id: Optional[int]=None
    rating: Optional[int]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadReviews(BaseModel):
    user_id: Optional[int]=None
    tour_id: Optional[int]=None
    rating: Optional[int]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostDestinations(BaseModel):
    name: Optional[str]=None
    slug: Optional[str]=None
    description: Optional[str]=None
    image_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDestinationsId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    slug: Optional[str]=None
    description: Optional[str]=None
    image_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTours(BaseModel):
    destination_id: Optional[int]=None
    title: Optional[str]=None
    price_per_person: Optional[Any]=None
    duration_days: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutToursId(BaseModel):
    id: int = Field(...)
    destination_id: Optional[int]=None
    title: Optional[str]=None
    price_per_person: Optional[Any]=None
    duration_days: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostReviews(BaseModel):
    user_id: Optional[int]=None
    tour_id: Optional[int]=None
    rating: Optional[int]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutReviewsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    tour_id: Optional[int]=None
    rating: Optional[int]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostBookings(BaseModel):
    user_id: Optional[int]=None
    tour_id: Optional[int]=None
    departure_date_dt: Optional[str]=None
    total_price: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBookingsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    tour_id: Optional[int]=None
    departure_date_dt: Optional[str]=None
    total_price: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    phone_number: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    phone_number: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteDestinationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_destinations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteToursIdQueryParams(BaseModel):
    """Query parameter validation for delete_tours_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReviewsIdQueryParams(BaseModel):
    """Query parameter validation for get_reviews_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReviewsIdQueryParams(BaseModel):
    """Query parameter validation for delete_reviews_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBookingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDestinationsIdQueryParams(BaseModel):
    """Query parameter validation for get_destinations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBookingsIdQueryParams(BaseModel):
    """Query parameter validation for get_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetToursIdQueryParams(BaseModel):
    """Query parameter validation for get_tours_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True

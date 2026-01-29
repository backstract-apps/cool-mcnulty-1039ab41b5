from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    daily_calories: Optional[Union[int, float]]=None
    macro_targets: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    daily_calories: Optional[Union[int, float]]=None
    macro_targets: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Foods(BaseModel):
    name: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    protein_g: Optional[float]=None
    fat_g: Optional[float]=None
    carb_g: Optional[float]=None


class ReadFoods(BaseModel):
    name: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    protein_g: Optional[float]=None
    fat_g: Optional[float]=None
    carb_g: Optional[float]=None
    class Config:
        from_attributes = True


class Recipes(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    servings: Optional[float]=None
    instructions: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadRecipes(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    servings: Optional[float]=None
    instructions: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class MealLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    log_date_dt: Optional[Any]=None
    meal_type: Optional[str]=None
    recipe_id: Optional[Union[int, float]]=None
    calories_consumed: Optional[Union[int, float]]=None


class ReadMealLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    log_date_dt: Optional[Any]=None
    meal_type: Optional[str]=None
    recipe_id: Optional[Union[int, float]]=None
    calories_consumed: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class MealPlans(BaseModel):
    user_id: Optional[Union[int, float]]=None
    start_date_dt: Optional[datetime.date]=None
    name: Optional[str]=None
    plan_data: Optional[str]=None
    is_active: Optional[Union[int, float]]=None


class ReadMealPlans(BaseModel):
    user_id: Optional[Union[int, float]]=None
    start_date_dt: Optional[datetime.date]=None
    name: Optional[str]=None
    plan_data: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True




class PostMealPlans(BaseModel):
    user_id: Optional[Union[int, float]]=None
    start_date_dt: Optional[Any]=None
    name: Optional[str]=None
    plan_data: Optional[str]=None
    is_active: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    daily_calories: Optional[Union[int, float]]=None
    macro_targets: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutFoodsId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    protein_g: Optional[Any]=None
    fat_g: Optional[Any]=None
    carb_g: Optional[Any]=None

    class Config:
        from_attributes = True



class PutMealLogsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    log_date_dt: Optional[str]=None
    meal_type: Optional[str]=None
    recipe_id: Optional[Union[int, float]]=None
    calories_consumed: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostMealLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    log_date_dt: Optional[str]=None
    meal_type: Optional[str]=None
    recipe_id: Optional[Union[int, float]]=None
    calories_consumed: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostRecipes(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    servings: Optional[Any]=None
    instructions: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    daily_calories: Optional[Union[int, float]]=None
    macro_targets: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostFoods(BaseModel):
    name: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    protein_g: Optional[Any]=None
    fat_g: Optional[Any]=None
    carb_g: Optional[Any]=None

    class Config:
        from_attributes = True



class PutMealPlansId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    start_date_dt: Optional[Any]=None
    name: Optional[str]=None
    plan_data: Optional[str]=None
    is_active: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutRecipesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    servings: Optional[Any]=None
    instructions: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRecipesIdQueryParams(BaseModel):
    """Query parameter validation for get_recipes_id"""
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


class GetMealLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMealLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRecipesIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFoodsIdQueryParams(BaseModel):
    """Query parameter validation for get_foods_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFoodsIdQueryParams(BaseModel):
    """Query parameter validation for delete_foods_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True

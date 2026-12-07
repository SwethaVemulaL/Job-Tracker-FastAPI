from fastapi import APIRouter,Depends,Query,HTTPException
from models import User,JobApplication
from schemas import (JobApplicationResponse,JobApplicationCreate,JobApplicationUpdate)
from sqlalchemy.orm import Session
from auth import get_current_user
from database import get_db
from typing import Literal
from sqlalchemy import or_ ,func
from job_logger import logger
from sqlalchemy.exc import SQLAlchemyError

router=APIRouter(prefix="/applications",
                 tags=["job applications"])

@router.get("/test_router")
def test_router():
    logger.info("router working successflly")
    return{"message":"router working successfully"}

@router.post("",response_model=JobApplicationResponse,status_code=201)
def create_job_application(job:JobApplicationCreate,
                           database:Session=Depends(get_db),
                           current_user:User=Depends(get_current_user)):
    job_details=JobApplication(
        company=job.company_name,
        job_title=job.job_position,
        status=job.status,
        user_id=current_user.id
    )
    try:
        database.add(job_details)
        database.commit()
    except SQLAlchemyError:
        database.rollback()
        raise
    database.refresh(job_details)

    logger.info(f"JobAplication {job_details.id} record saved sucessfully")
    logger.info(f"JobApplication {job_details.id} record reloaded")
    return job_details

@router.get("",response_model=list[JobApplicationResponse],status_code=200)
def get_all_JobApplications(database:Session=Depends(get_db),
                            current_user:User=Depends(get_current_user),
                            #page:int=1,limit:int=10 -->normal way
                            page:int=Query(default=1,ge=1),
                            limit:int=Query(default=10,ge=1,le=100),
                            search:str=None,
                            status:str|None=None,
                            sort_order:Literal['asc','desc']='asc'):# max=100 record ,min=1,None=optional
    offset=(page-1)*limit # offset start from 0 if we use deafult page and limit values above
    db_query=database.query(JobApplication).filter(
        JobApplication.user_id==current_user.id
    )
    if search:
        db_query=db_query.filter(
            or_(
                JobApplication.company.ilike(f"%{search}%"),
                JobApplication.job_title.ilike(f"%{search}%")
            )
        )
    if status:
        db_query=db_query.filter(
            JobApplication.status.ilike(status)
        )
    if sort_order=="desc":
        db_query=db_query.order_by(JobApplication.id.desc())
    else:
        db_query=db_query.order_by(JobApplication.id.asc())
    appls=db_query.offset(offset).limit(limit).all()
                            
    return appls

@router.get("/statistics")
def get_statistic(database:Session=Depends(get_db),
                  currunt_user:User=Depends(get_current_user)):
    db_query=database.query(JobApplication).filter(
        JobApplication.user_id==currunt_user.id
    ).count()
    status_count=database.query(
        func.lower(JobApplication.status),
        func.count(JobApplication.id)
        ).filter(
            JobApplication.user_id==currunt_user.id
        ).group_by(
            JobApplication.status
        ).all()

    
    """status_code=db_query.with_entities(
        JobApplication.status,
        func.count(JobApplication.id)
    ).group_by(
        JobApplication.status
    ).all()"""
    
    return{"total_count":db_query,
        "status_count":dict(status_count)}


@router.get("/{application_id}",response_model=JobApplicationResponse,status_code=200)
def get_single_application(application_id:int,
                           database:Session=Depends(get_db),
                           current_user:User=Depends(get_current_user)):

    appli=database.query(JobApplication).filter(
        JobApplication.id==application_id,
        JobApplication.user_id==current_user.id
    ).first()
    if appli is None:
        #logger.warning("Job application not found")
        raise HTTPException(
            status_code=404,
            detail="Job application not found"
        )
    
    return appli


@router.patch("/{application_id}",response_model=JobApplicationResponse,status_code=200)
def changing_application(application_id:int,
                         job_update:JobApplicationUpdate,
                         database:Session=Depends(get_db),
                         current_user:User=Depends(get_current_user)):

    application=database.query(JobApplication).filter(
        JobApplication.id==application_id,
        JobApplication.user_id==current_user.id
    ).first()

    if application is None:
       # logger.warning("Job application not found") handle global
        raise HTTPException(
            status_code=404,
            detail="application not found"
        )
    changes=job_update.model_dump(
        exclude_unset=True,
        exclude_none=True
    )
    try:
        for key,value in changes.items():
            setattr(application,key,value)
        database.commit()
    except SQLAlchemyError:
        database.rollback()
        raise
    database.refresh(application)
    logger.info(f"application {application_id} updated ")
    logger.info(f"updated {application_id} records reloaded")
    return application

@router.delete("/{application_id}",status_code=204)
def delete_application(application_id:int,
                       database:Session=Depends(get_db),
                       current_user:User=Depends(get_current_user)):
    application=database.query(JobApplication).filter(
        JobApplication.id==application_id,
        JobApplication.user_id==current_user.id
    ).first()

    if application is None:
        #logger.warning("Job application not found")
        raise HTTPException(
            status_code=404,
            detail="application not found"
        )
    try:
        database.delete(application)
        database.commit()
    except SQLAlchemyError:
        database.rollback()
        raise

    logger.info(f"application {application_id} deleted successfully")






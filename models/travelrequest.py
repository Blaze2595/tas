from pydantic import BaseModel

class travelRequestData(BaseModel):
    requesterId : str
    requesterEmail : str
    requestorUniqueName : str
    travelType : str
    accomodationRequired : bool
    ownArrangement : bool
    travelPurpose : str
    proxyId : str
    onwardDate : str
    onwardDestination : str
    onwardOrigin : str
    onwardTravelMode : str
    returnDate : str
    returnOrigin : str
    returnDestination : str
    returnTravelMode : str
    projectId : int
    projectDuration : str
    passportNumber : str
    passportIssueDate : str
    passportExpiryDate : str
    visaTypeId : int
    visaNumber : str
    visaIssueDate : str
    visaExpiryDate : str
    travelBillable : str
    isInternationalTravel : bool